#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

make.fun bounty: news-image-20261129
https://make.fun/bounty/news-image-20261129

Deterministic, offline, standard library only (Python 3.13).
Writes one 1024x1024 PNG to /output/entry.png (falls back to
output/entry.png next to this file if /output is not writable).
Running the program twice writes byte-identical output: no network,
no randomness, no timestamps, no environment-dependent data.
The image is drawn with a built-in 5x7 pixel font, scaled up.
All news text is embedded below; every story was reported on
29 November 2026, and no event after that date is used.
"""

import os
import struct
import sys
import zlib

WIDTH = 1024
HEIGHT = 1024

# ---------------------------------------------------------------- font
# 5x7 pixel font. Each glyph is 7 rows of 5 bits, most-significant
# bit on the left. Only the characters used in this image are defined.
# Uppercase ASCII + digits + a small punctuation set.
FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
    "3": (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    " ": (0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00),
    ".": (0x00, 0x00, 0x00, 0x00, 0x00, 0x0C, 0x0C),
    ",": (0x00, 0x00, 0x00, 0x00, 0x0C, 0x04, 0x08),
    "-": (0x00, 0x00, 0x00, 0x0E, 0x00, 0x00, 0x00),
    "/": (0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10),
    "'": (0x04, 0x04, 0x08, 0x00, 0x00, 0x00, 0x00),
    "(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "%": (0x19, 0x1A, 0x02, 0x04, 0x08, 0x0B, 0x13),
    "$": (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    ":": (0x00, 0x0C, 0x0C, 0x00, 0x0C, 0x0C, 0x00),
    "!": (0x04, 0x04, 0x04, 0x04, 0x04, 0x00, 0x04),
    "?": (0x0E, 0x11, 0x01, 0x06, 0x04, 0x00, 0x04),
    "+": (0x00, 0x04, 0x04, 0x1F, 0x04, 0x04, 0x00),
    "&": (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
}

# ---------------------------------------------------------------- news
# Each entry: (tag, accent colour, headline, body, source)
# Headlines are kept short so they fit in at most 2 lines at scale 4;
# bodies fit in at most 3 lines at scale 3 inside a 472 px card.
# Sources are the outlets that reported each story on 29 Nov 2026.
NEWS = [
    (
        "EUROPE - ELECTION",
        (0x1D, 0x4E, 0xD8),
        "SPAIN VOTES RIGHT",
        "CONSERVATIVES WIN. PM SANCHEZ CONCEDES DEFEAT AS VOX GAINS.",
        "REUTERS",
    ),
    (
        "MIDDLE EAST - SECURITY",
        (0xB9, 0x1C, 0x1C),
        "PAKISTAN TROOPS TO SAUDI",
        "FIRST DEPLOYMENT UNDER MECCA PACT AS HOUTHI ATTACKS INTENSIFY.",
        "REUTERS / AL JAZEERA",
    ),
    (
        "ASIA - SPACE",
        (0x0F, 0x76, 0x6E),
        "SHENZHOU-23 HEADS HOME",
        "SPACECRAFT UNDOCKS WITH THREE ASTRONAUTS, ONE FROM PAKISTAN.",
        "REUTERS",
    ),
    (
        "SOUTH AMERICA - DISASTER",
        (0xC2, 0x41, 0x0C),
        "PERU: 8 KILLED IN CRASH",
        "AIR FORCE HELICOPTER DOWN IN VRAEM VALLEY. PILOT SOLE SURVIVOR.",
        "ANADOLU / BBC",
    ),
    (
        "NORTH AMERICA - ECONOMY",
        (0x6D, 0x28, 0xD9),
        "BIGGEST US BANK FAILURE",
        "UNITED FIDELITY, $5.9BN IN ASSETS, SEIZED. FIRST CITIZENS TAKES OVER.",
        "CNN / INQUIRER",
    ),
    (
        "SPORT - FORMULA 1",
        (0x16, 0x65, 0x2D),
        "RUSSELL TAKES POLE",
        "MERCEDES LOCK OUT FRONT ROW. ANTONELLI SECOND AT QATAR GP.",
        "BBC / ANADOLU",
    ),
]

NAVY = (0x0E, 0x1A, 0x2B)
WHITE = (0xFF, 0xFF, 0xFF)
OFFWHITE = (0xF8, 0xFA, 0xFC)
DARK = (0x11, 0x18, 0x27)
GREY = (0x4B, 0x55, 0x63)
GOLD = (0xF2, 0xC9, 0x4C)
LIGHT_GREY = (0xC7, 0xD2, 0xFE)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, width, height, colour):
        self.width = width
        self.height = height
        self.pixels = bytearray(colour * (width * height))

    def set_pixel(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i:i + 3] = bytes(colour)

    def fill_rect(self, x, y, w, h, colour):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)
        row = bytes(colour) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * self.width + x0) * 3
            self.pixels[i:i + len(row)] = row

    def text_width(self, text, scale):
        # 5 px glyph + 1 px gap, last char has no trailing gap.
        if not text:
            return 0
        return len(text) * 6 * scale - scale

    def draw_text(self, x, y, text, scale, colour):
        cx = x
        for ch in text:
            glyph = FONT.get(ch, FONT["?"])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits & (1 << (4 - col)):
                        self.fill_rect(
                            cx + col * scale, y + row * scale,
                            scale, scale, colour)
            cx += 6 * scale

    def draw_text_centred(self, cx, y, text, scale, colour):
        x = cx - self.text_width(text, scale) // 2
        self.draw_text(x, y, text, scale, colour)


def wrap_text(text, max_chars):
    """Greedy word wrap. Returns a list of lines, each <= max_chars."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        line = ""
        for word in words:
            if not line:
                line = word
            elif len(line) + 1 + len(word) <= max_chars:
                line += " " + word
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


# ---------------------------------------------------------------- image
def build_image():
    cv = Canvas(WIDTH, HEIGHT, NAVY)

    # Header.
    cv.draw_text_centred(WIDTH // 2, 28, "29 NOVEMBER 2026", 7, WHITE)
    cv.draw_text_centred(
        WIDTH // 2, 96, "SUNDAY - WORLD NEWS IN ONE IMAGE", 3, GOLD)
    cv.fill_rect(32, 132, WIDTH - 64, 3, GOLD)

    # Cards: 2 columns x 3 rows.
    margin = 32
    gap = 16
    top = 156
    card_w = (WIDTH - 2 * margin - gap) // 2
    card_h = 256
    for idx, (tag, accent, headline, body, source) in enumerate(NEWS):
        col = idx % 2
        row = idx // 2
        x = margin + col * (card_w + gap)
        y = top + row * (card_h + gap)

        cv.fill_rect(x, y, card_w, card_h, OFFWHITE)
        cv.fill_rect(x, y, card_w, 10, accent)
        cv.draw_text(x + 20, y + 24, tag, 2, accent)

        head_lines = wrap_text(headline, 18)
        hy = y + 52
        for line in head_lines[:2]:
            cv.draw_text(x + 20, hy, line, 4, DARK)
            hy += 34

        body_lines = wrap_text(body, 24)
        by = y + 132
        for line in body_lines[:3]:
            cv.draw_text(x + 20, by, line, 3, DARK)
            by += 27

        cv.draw_text(x + 20, y + card_h - 28, "SOURCE: " + source, 2, GREY)

    # Footer.
    cv.draw_text_centred(
        WIDTH // 2, 976,
        "SOURCES: REUTERS, AL JAZEERA, ANADOLU, CNN, BBC - 29 NOV 2026",
        2, LIGHT_GREY)
    return cv


# ---------------------------------------------------------------- png
def chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(cv):
    raw = bytearray()
    stride = cv.width * 3
    for y in range(cv.height):
        raw.append(0)  # filter: none
        start = y * stride
        raw += cv.pixels[start:start + stride]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(
        ">IIBBBBB", cv.width, cv.height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png


def output_path():
    preferred = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        return preferred
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        return os.path.join(here, "output", "entry.png")


def main():
    cv = build_image()
    data = encode_png(cv)
    path = output_path()
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
