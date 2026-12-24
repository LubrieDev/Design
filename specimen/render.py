#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Records plates.html into docs/images/, in light and dark: an animated WebP that plays once
and a still of its last frame, for people who ask for less motion. Needs Firefox and Pillow.

Usage: python3 specimen/render.py [plate ...]"""
import base64
import io
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "docs" / "images"
PAGE = HERE / "plates.html"
WIDTH = 1280
SCALE = 1.25  # 1600 px wide
FRAME = 25  # ms, 40 frames per second
WORKERS = 6
COARSE = {"family": 16}  # plates with hundreds of fading pieces: step between shades while they move
SCREEN = (int(WIDTH * SCALE), 3000)  # must hold the tallest plate


class Firefox:
    """The few Marionette commands needed to load a page and photograph it."""

    def __enter__(self):
        self.profile = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        Path(self.profile.name, "user.js").write_text('user_pref("marionette.port", 0);\n')
        self.process = subprocess.Popen(
            ["firefox", "--headless", "--no-remote", "--marionette", "--profile", self.profile.name,
             f"--window-size={SCREEN[0]},{SCREEN[1]}"],
            env={**os.environ, "MOZ_HEADLESS_WIDTH": str(SCREEN[0]), "MOZ_HEADLESS_HEIGHT": str(SCREEN[1])},
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        try:
            port = Path(self.profile.name, "MarionetteActivePort")
            limit = time.time() + 40
            while not (port.exists() and port.read_text().strip()):
                if time.time() > limit or self.process.poll() is not None:
                    raise SystemExit("Firefox did not start")
                time.sleep(0.05)
            self.socket = socket.create_connection(("127.0.0.1", int(port.read_text())), timeout=60)
            self.stream = self.socket.makefile("rb")
            self.read()
            self.ask("WebDriver:NewSession")
            self.ask("WebDriver:SetWindowRect", x=0, y=0, width=SCREEN[0], height=SCREEN[1])
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_):
        self.process.terminate()
        self.process.wait(20)
        self.profile.cleanup()

    def read(self):
        size = b""
        while (c := self.stream.read(1)) != b":":
            if not c:
                raise SystemExit("Firefox closed the connection")
            size += c
        return json.loads(self.stream.read(int(size)))

    def ask(self, command, **values):
        message = json.dumps([0, 1, command, values]).encode()
        self.socket.sendall(b"%d:%s" % (len(message), message))
        _, _, error, result = self.read()
        if error:
            raise SystemExit(f"{command}: {error['message']}")
        return result

    def run(self, script):
        return self.ask("WebDriver:ExecuteScript", script=script, args=[])["value"]


class Film:
    """Writes the animated WebP: each frame holds, without loss, only the pixels that changed.
    The usual encoders skip the faint changes of a slow fade, and those add up to ghosts."""

    def __init__(self, step=1):
        self.step = step
        self.last = None
        self.frames = []  # [x, y, width, height, ms, image data]

    def coarse(self, image):
        """Fewer shades, counted from the background so that it keeps its exact color."""
        table = []
        for base in image.getpixel((0, 0)):
            table += [max(0, min(255, base + round((v - base) / self.step) * self.step)) for v in range(256)]
        return image.point(table)

    def add(self, image, ms, final=False):
        if self.step > 1 and not final:
            image = self.coarse(image)
        if self.last is None:
            changed = Image.new("L", image.size, 255)
        else:
            r, g, b = ImageChops.difference(image, self.last).split()
            changed = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: 255 if v else 0)
        self.last = image
        box = changed.getbbox()
        if not box:
            self.frames[-1][4] += ms
            return
        x, y = box[0] & ~1, box[1] & ~1  # the format only takes even offsets
        box = (x, y, *box[2:])
        piece = image.crop(box)
        piece.putalpha(changed.crop(box))
        data = io.BytesIO()
        piece.save(data, "webp", lossless=True, quality=50, method=3)
        self.frames.append([x, y, *piece.size, ms, self.pixels(data.getvalue())])

    @staticmethod
    def pixels(file):
        """The VP8L chunk of a still WebP."""
        at = 12
        while file[at:at + 4] != b"VP8L":
            size = int.from_bytes(file[at + 4:at + 8], "little")
            at += 8 + size + size % 2
        size = int.from_bytes(file[at + 4:at + 8], "little")
        return file[at:at + 8 + size + size % 2]

    def save(self, path):
        def u24(n):
            return n.to_bytes(3, "little")

        def chunk(name, data):
            return name + len(data).to_bytes(4, "little") + data

        width, height = self.last.size
        body = chunk(b"VP8X", bytes([0x12, 0, 0, 0]) + u24(width - 1) + u24(height - 1))
        # The last two bytes are the number of loops: it plays once and stays on the last frame.
        body += chunk(b"ANIM", bytes(4) + (1).to_bytes(2, "little"))
        for x, y, w, h, ms, data in self.frames:
            body += chunk(b"ANMF", u24(x // 2) + u24(y // 2) + u24(w - 1) + u24(h - 1) + u24(ms) + b"\0" + data)
        path.write_bytes(chunk(b"RIFF", b"WEBP" + body))


def record(job):
    plate, theme = job
    with Firefox() as firefox:
        firefox.ask("WebDriver:Navigate", url=f"{PAGE.as_uri()}?plate={plate}&theme={theme}&scale={SCALE}&record")
        clock = "window.clock"
        firefox.run(f"{clock}.seek(0); return document.fonts.ready.then(() => true)")
        length = firefox.run(f"return {clock}.length")
        element = next(iter(firefox.ask("WebDriver:FindElement", using="css selector", value=".plate")["value"].values()))
        film = Film(COARSE.get(plate, 1))
        count = int(length // FRAME) + 2
        for i in range(count):
            firefox.run(f"{clock}.seek({i * FRAME})")
            png = firefox.ask("WebDriver:TakeScreenshot", id=element, full=False)["value"]
            film.add(Image.open(io.BytesIO(base64.b64decode(png))).convert("RGB"), FRAME, i == count - 1)
    file = OUT / f"{plate}-{theme}.webp"
    film.save(file)
    film.last.save(OUT / f"{plate}-{theme}-still.webp", lossless=True, method=6)
    return f"{file.relative_to(HERE.parent)}  {length / 1000:.1f} s  {file.stat().st_size // 1024} KB"


def main():
    plates = re.findall(r'<section class="plate" data-plate="(\w+)"', PAGE.read_text())
    wanted = sys.argv[1:] or plates
    if set(wanted) - set(plates):
        raise SystemExit(f"Plates: {', '.join(plates)}")
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(WORKERS) as pool:
        for line in pool.map(record, [(p, t) for p in wanted for t in ("light", "dark")]):
            print(line, flush=True)


if __name__ == "__main__":
    main()
