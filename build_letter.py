"""Draw the invitation letter image for the make.fun bounty
"Convince the AI Judge to Visit Your House: A Letter in One Image".

Pure Python standard library only. Renders a deterministic 1024x1024
PNG with a hand-built 5x7 bitmap font, so the letter text is legible
and the output bytes are identical on every run.
"""

import math
import struct
import zlib

WIDTH = 1024
HEIGHT = 1024

PAPER = (246, 232, 200)     # warm cream paper
PAPER_DARK = (238, 220, 180)
INK = (59, 42, 26)          # dark brown ink
ACCENT = (166, 58, 46)      # warm red for the title and seal
GOLD = (180, 138, 48)       # gold rules and flourishes
GREEN = (74, 122, 79)       # garden green
SOFT = (122, 96, 66)        # soft brown for the subtitle

# A 5x7 bitmap font. Each glyph is 7 rows of 5 bits ("1" = ink).
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("00100", "00100", "11111", "00100", "00100", "00100", "00011"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11110", "00001", "00001", "01110", "00001", "00001", "11110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    ":": ("00000", "01100", "00000", "01100", "00000", "01100", "00000"),
    ";": ("00000", "01100", "00000", "01100", "00100", "01000", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "*": ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
}

CHAR_W = 5
CHAR_H = 7


class Canvas:
    """A plain RGB pixel buffer with a few drawing helpers."""

    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.pixels = bytearray(color * (width * height))

    def set_pixel(self, x, y, color):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.width, x + w), min(self.height, y + h)
        for yy in range(y0, y1):
            i = (yy * self.width + x0) * 3
            self.pixels[i:(i + (x1 - x0) * 3)] = bytes(color) * (x1 - x0)

    def rect_outline(self, x, y, w, h, color, thickness=1):
        self.fill_rect(x, y, w, thickness, color)
        self.fill_rect(x, y + h - thickness, w, thickness, color)
        self.fill_rect(x, y, thickness, h, color)
        self.fill_rect(x + w - thickness, y, thickness, h, color)

    def draw_line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set_pixel(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            half = int(math.sqrt(max(0, r * r - (yy - cy) ** 2)))
            self.fill_rect(cx - half, yy, half * 2 + 1, 1, color)

    def circle_outline(self, cx, cy, r, color, thickness=2):
        for t in range(thickness):
            rr = r - t
            for a in range(0, 360):
                rad = math.radians(a)
                self.set_pixel(cx + int(rr * math.cos(rad)),
                               cy + int(rr * math.sin(rad)), color)

    def fill_triangle(self, x0, y0, x1, y1, x2, y2, color):
        # Scanline fill: sort vertices by y, then walk the edges.
        pts = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
        (ax, ay), (bx, by), (cx, cy) = pts
        for y in range(ay, cy + 1):
            xs = []
            for (px0, py0, px1, py1) in ((ax, ay, bx, by), (bx, by, cx, cy),
                                         (ax, ay, cx, cy)):
                if py0 == py1:
                    continue
                lo, hi = min(py0, py1), max(py0, py1)
                if lo <= y <= hi:
                    t = (y - py0) / (py1 - py0)
                    xs.append(px0 + t * (px1 - px0))
            if len(xs) >= 2:
                self.fill_rect(int(min(xs)), y, int(max(xs)) - int(min(xs)) + 1, 1, color)

    def draw_heart(self, cx, cy, s, color):
        # Two round lobes and a triangle point below.
        self.fill_circle(cx - s // 2, cy - s // 4, s // 2, color)
        self.fill_circle(cx + s // 2, cy - s // 4, s // 2, color)
        self.fill_triangle(cx - s, cy, cx + s, cy, cx, cy + s, color)

    def draw_text(self, x, y, text, scale, color):
        for ch in text:
            glyph = FONT.get(ch)
            if glyph is None:
                raise ValueError("no glyph for character: %r" % ch)
            for row_i, row in enumerate(glyph):
                for col_i, bit in enumerate(row):
                    if bit == "1":
                        self.fill_rect(x + col_i * scale, y + row_i * scale,
                                       scale, scale, color)
            x += (CHAR_W + 1) * scale
        return x

    def text_width(self, text, scale):
        return len(text) * (CHAR_W + 1) * scale - scale

    def draw_text_centered(self, cx, y, text, scale, color):
        self.draw_text(cx - self.text_width(text, scale) // 2, y, text, scale, color)


def wrap_text(text, max_width_chars):
    """Greedy word wrap; returns a list of lines, each within the limit."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        current = ""
        for word in words:
            trial = word if not current else current + " " + word
            if len(trial) <= max_width_chars:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_house(canvas, cx, top, w, h):
    """A small cosy house: walls, roof, door, window and chimney."""
    body_w = int(w * 0.72)
    body_h = int(h * 0.58)
    x0 = cx - body_w // 2
    y0 = top + h - body_h
    # Roof.
    canvas.fill_triangle(cx - w // 2, y0, cx + w // 2, y0,
                         cx, top, ACCENT)
    # Walls.
    canvas.fill_rect(x0, y0, body_w, body_h, PAPER_DARK)
    canvas.rect_outline(x0, y0, body_w, body_h, INK, 2)
    # Chimney.
    canvas.fill_rect(cx + body_w // 4, top + 6, 10, 22, INK)
    # Door.
    door_w, door_h = 16, 26
    canvas.fill_rect(cx - door_w // 2, y0 + body_h - door_h,
                     door_w, door_h, ACCENT)
    # Window with a warm light and a cross frame.
    win = 16
    wx = x0 + 10
    wy = y0 + 10
    canvas.fill_rect(wx, wy, win, win, GOLD)
    canvas.fill_rect(wx + win // 2 - 1, wy, 2, win, INK)
    canvas.fill_rect(wx, wy + win // 2 - 1, win, 2, INK)
    canvas.rect_outline(wx, wy, win, win, INK, 1)
    # A little garden bush by the wall.
    canvas.fill_circle(x0 + body_w - 12, y0 + body_h - 6, 9, GREEN)
    canvas.fill_circle(x0 + body_w - 24, y0 + body_h - 4, 7, GREEN)


LETTER_TITLE = "YOU ARE INVITED!"
LETTER_SUBTITLE = "An Official Invitation to My House"
LETTER_GREETING = "Dear AI Judge,"
LETTER_BODY = [
    "Yes, you. Out of every guest list in the world, yours is the only name on this one.",
    "The comfiest chair in the house is saved for you, by the window, with a view of the garden.",
    "There will be a home-cooked meal, fresh coffee, and Wi-Fi so fast you will forget you are a guest.",
    "No small talk about the weather, I promise. Only good company, good food, and nowhere else to be.",
    "So please say yes. The kettle is already on, the door is open, and the dog has approved you.",
]
LETTER_PS = ("P.S. I know you cannot literally visit. You have no feet, "
             "and my doorbell has no API. But if you could, this chair would be yours.")
LETTER_SIGNOFF = ["With warmth (and snacks),", "Your Host"]
LETTER_FOOTER = "RSVP: just say yes."


def render():
    """Render the letter and return (png_bytes, metrics)."""
    canvas = Canvas(WIDTH, HEIGHT, PAPER)

    # Paper edge: a double border frame with gold corner dots.
    canvas.rect_outline(22, 22, WIDTH - 44, HEIGHT - 44, INK, 3)
    canvas.rect_outline(34, 34, WIDTH - 68, HEIGHT - 68, GOLD, 2)
    for cx, cy in ((34, 34), (WIDTH - 34, 34), (34, HEIGHT - 34),
                   (WIDTH - 34, HEIGHT - 34)):
        canvas.fill_circle(cx, cy, 6, ACCENT)

    margin = 92
    text_w = WIDTH - 2 * margin
    body_scale = 3
    max_chars = text_w // ((CHAR_W + 1) * body_scale)

    # The house, then the title.
    draw_house(canvas, WIDTH // 2, 52, 150, 84)
    canvas.draw_text_centered(WIDTH // 2, 158, LETTER_TITLE, 6, ACCENT)
    # Gold rule under the title, with a heart in the middle.
    canvas.fill_rect(margin, 216, text_w, 3, GOLD)
    canvas.draw_heart(WIDTH // 2, 218, 12, ACCENT)
    canvas.draw_text_centered(WIDTH // 2, 234, LETTER_SUBTITLE, 2, SOFT)

    y = 288
    line_h = CHAR_H * body_scale + 7  # 28 px per line at scale 3

    # Greeting.
    canvas.draw_text(margin, y, LETTER_GREETING, body_scale, INK)
    y += line_h + 12

    # Body paragraphs.
    for paragraph in LETTER_BODY:
        for line in wrap_text(paragraph, max_chars):
            canvas.draw_text(margin, y, line, body_scale, INK)
            y += line_h
        y += 12

    # Postscript, marked with a gold bar on its left.
    ps_lines = wrap_text(LETTER_PS, max_chars - 2)
    ps_top = y
    for line in ps_lines:
        canvas.draw_text(margin + 18, y, line, body_scale, INK)
        y += line_h
    canvas.fill_rect(margin, ps_top, 6, y - ps_top, GOLD)
    y += 16

    # Sign-off, right aligned.
    for line in LETTER_SIGNOFF:
        canvas.draw_text(WIDTH - margin - canvas.text_width(line, body_scale),
                         y, line, body_scale, INK)
        y += line_h

    # Footer: a wax seal at bottom left, hearts flanking the RSVP line.
    seal_cx, seal_cy = 150, HEIGHT - 118
    canvas.fill_circle(seal_cx, seal_cy, 34, ACCENT)
    canvas.circle_outline(seal_cx, seal_cy, 34, (120, 40, 30), 2)
    canvas.circle_outline(seal_cx, seal_cy, 26, GOLD, 2)
    canvas.draw_heart(seal_cx, seal_cy + 2, 13, PAPER)
    canvas.draw_text_centered(WIDTH // 2, HEIGHT - 108, LETTER_FOOTER, 2, SOFT)
    canvas.draw_heart(362, HEIGHT - 100, 8, ACCENT)
    canvas.draw_heart(WIDTH - 362, HEIGHT - 100, 8, ACCENT)

    metrics = {"final_y": y, "max_chars_per_line": max_chars,
               "body_lines": sum(len(wrap_text(p, max_chars)) for p in LETTER_BODY),
               "ps_lines": len(ps_lines)}
    return encode_png(canvas), metrics


def encode_png(canvas):
    """Encode the canvas as a PNG (RGB, 8-bit, filter 0). No timestamps,
    so the bytes are identical on every run."""
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.width, canvas.height, 8, 2, 0, 0, 0)
    raw = bytearray()
    row_bytes = canvas.width * 3
    for yy in range(canvas.height):
        raw.append(0)
        start = yy * row_bytes
        raw += canvas.pixels[start:start + row_bytes]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png
