#!/usr/bin/env python3
"""Draw the Soundproof Dome Cat entry picture (1024x1024, no text anywhere).

Scene: a frantic little alarm clock (megaphone in one hand, clashing
cymbals in the other, bells shaking, sweat flying) screams at a huge
orange cat that sleeps blissfully curled on a cushion inside a glass
soundproof dome. The sound arcs bounce off the dome and never reach
the cat, who dreams of a fish.

Rendered at 3x and downsampled for clean edges. Deterministic: no
randomness, no fonts, no external assets.
"""
import math
from PIL import Image, ImageDraw

S = 3                      # supersample factor
W = 1024 * S
OUT = "entry.png"

INK = (64, 42, 28)         # warm dark outline
CREAM = (252, 240, 214)
ORANGE = (242, 140, 40)
ORANGE_D = (201, 102, 22)
ORANGE_L = (255, 190, 110)
RED = (226, 59, 46)
RED_D = (168, 36, 28)
GOLD = (250, 197, 66)
TEAL = (38, 150, 150)
TEAL_D = (24, 106, 112)
GLASS = (170, 220, 240)
SWEAT = (90, 180, 235)
PINK = (250, 160, 165)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


class Canvas:
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img, "RGBA")

    def ellipse(self, x0, y0, x1, y1, fill, outline=INK, w=7):
        self.d.ellipse(box(x0, y0, x1, y1), fill=fill,
                       outline=outline, width=sc(w) if outline else 1)

    def circle(self, cx, cy, r, fill, outline=INK, w=7):
        self.ellipse(cx - r, cy - r, cx + r, cy + r, fill, outline, w)

    def line(self, seq, fill, w=7):
        p = pts(seq)
        self.d.line(p, fill=fill, width=sc(w), joint="curve")
        r = sc(w) / 2
        for x, y in (p[0], p[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def poly(self, seq, fill, outline=INK, w=7):
        self.d.polygon(pts(seq), fill=fill)
        if outline:
            self.line(list(seq) + [seq[0]], outline, w)

    def arc(self, x0, y0, x1, y1, a0, a1, fill, w=7):
        self.d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(w))

    def rrect(self, x0, y0, x1, y1, rad, fill, outline=INK, w=7):
        self.d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(rad),
                                 fill=fill, outline=outline,
                                 width=sc(w) if outline else 1)


def background(c):
    # dawn wall: soft vertical gradient
    top, bot = (250, 226, 178), (253, 243, 219)
    for y in range(0, 812, 4):
        t = y / 812
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        c.d.rectangle([0, sc(y), W, sc(y + 4)], fill=col)
    # pale rising sun, top-left, behind the clock
    c.circle(150, 150, 95, (255, 214, 130), outline=None)
    c.circle(150, 150, 72, (255, 228, 160), outline=None)
    # wooden floor
    c.d.rectangle([0, sc(812), W, W], fill=(216, 158, 102))
    c.line([(0, 812), (1024, 812)], INK, 6)
    for y in (862, 918, 976):
        c.line([(0, y), (1024, y)], (186, 128, 74), 4)
    for x, y in ((180, 812), (560, 862), (880, 812), (330, 918),
                 (720, 918), (120, 976), (640, 976)):
        c.line([(x, y), (x, y + 50)], (186, 128, 74), 4)
    # rug under the dome
    c.ellipse(420, 838, 1010, 952, (196, 96, 84), outline=INK, w=6)
    c.ellipse(462, 856, 968, 934, (222, 128, 108), outline=None)


def cat_and_cushion(c):
    # teal cushion the cat is melted into
    c.ellipse(505, 762, 975, 892, TEAL, w=8)
    c.ellipse(540, 786, 940, 866, (64, 176, 172), outline=None)
    for x in (545, 620, 860, 935):          # cushion buttons / tassels
        c.circle(x, 852, 9, TEAL_D, outline=None)
    # curled body: one huge orange loaf-blob
    c.ellipse(520, 578, 958, 852, ORANGE, w=9)
    # lighter belly patch
    c.ellipse(600, 692, 905, 848, ORANGE_L, outline=None)
    # back stripes
    for x0, y0, x1, y1 in ((760, 592, 800, 660), (832, 606, 866, 678),
                           (896, 640, 922, 712)):
        c.line([(x0, y0), ((x0 + x1) // 2 + 8, (y0 + y1) // 2), (x1, y1)],
               ORANGE_D, 13)
    # breathing curve on the belly
    c.arc(655, 700, 845, 830, 15, 165, ORANGE_D, 7)
    # tail wrapped around the front, striped, cream tip
    tail = [(905, 800), (845, 848), (740, 864), (640, 856), (575, 830)]
    c.line(tail, INK, 58)
    c.line(tail, ORANGE, 44)
    for x, y in ((845, 838), (765, 856), (688, 856)):
        c.line([(x, y - 20), (x + 6, y + 18)], ORANGE_D, 11)
    # head resting on the left of the body
    # ears first (behind head)
    c.poly([(528, 592), (540, 492), (612, 556)], ORANGE, w=8)
    c.poly([(648, 548), (706, 468), (724, 570)], ORANGE, w=8)
    c.poly([(548, 568), (556, 522), (590, 554)], PINK, outline=None)
    c.poly([(672, 540), (700, 498), (706, 552)], PINK, outline=None)
    c.circle(618, 662, 122, ORANGE, w=9)
    # forehead stripes
    for x in (578, 618, 658):
        c.line([(x, 556), (x, 592)], ORANGE_D, 11)
    # blissful closed eyes: two happy downward curves
    c.arc(532, 634, 606, 700, 25, 155, INK, 9)
    c.arc(638, 634, 712, 700, 25, 155, INK, 9)
    # nose + tiny contented mouth, centered between the eyes
    c.poly([(608, 684), (638, 684), (623, 702)], (240, 110, 125), w=5)
    c.arc(590, 690, 624, 724, 10, 150, INK, 6)
    c.arc(622, 690, 656, 724, 30, 170, INK, 6)
    # blush + whiskers (kept inside the glass)
    c.ellipse(528, 702, 584, 734, (252, 178, 150), outline=None)
    c.ellipse(664, 702, 720, 734, (252, 178, 150), outline=None)
    for dy in (-14, 4, 22):
        c.line([(544, 702 + dy), (492, 696 + dy * 2)], INK, 5)
    # front paw tucked under the chin, toe lines
    c.ellipse(548, 762, 632, 830, ORANGE, w=8)
    c.ellipse(628, 762, 712, 830, ORANGE, w=8)
    for x in (590, 670):
        c.line([(x, 776), (x, 802)], ORANGE_D, 6)


def dream_bubble(c):
    # thought trail from the cat's head up to the bubble
    c.circle(648, 492, 13, (255, 255, 255), w=5)
    c.circle(684, 452, 20, (255, 255, 255), w=5)
    # bubble with a fish in it
    c.ellipse(700, 318, 918, 452, (255, 255, 255), w=7)
    # fish: body, tail, fin, eye
    c.poly([(838, 385), (886, 348), (886, 422)], TEAL, w=6)
    c.ellipse(726, 344, 856, 426, (64, 176, 172), w=6)
    c.poly([(782, 352), (806, 322), (822, 356)], TEAL_D, w=5)
    c.circle(756, 378, 8, INK, outline=None)
    c.arc(782, 356, 822, 414, 270, 90, TEAL_D, 6)
    for x, y, r in ((742, 332, 7), (768, 318, 5)):
        c.circle(x, y, r, GLASS, outline=TEAL_D, w=3)


def dome(c):
    # bell-jar glass: arched top, straight sides, sitting on a tray.
    cx, cy, rx, ry = 732, 572, 262, 288
    shape = []
    for i in range(37):
        a = math.pi - math.pi * i / 36
        shape.append((cx + rx * math.cos(a), cy - ry * math.sin(a)))
    shape += [(cx + rx, 880), (cx - rx, 880)]
    glass = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    g = Canvas(glass)
    g.d.polygon(pts(shape), fill=GLASS + (64,))
    c.img.alpha_composite(glass)
    # outline: arch + sides
    arch = [(cx + rx * math.cos(math.pi - math.pi * i / 36),
             cy - ry * math.sin(math.pi - math.pi * i / 36))
            for i in range(37)]
    c.line(arch, (46, 96, 110), 10)
    c.line([(cx - rx, cy), (cx - rx, 880)], (46, 96, 110), 10)
    c.line([(cx + rx, cy), (cx + rx, 880)], (46, 96, 110), 10)
    # two glass highlight streaks
    c.line([(566, 458), (602, 362), (644, 326)], (255, 255, 255), 12)
    c.line([(905, 640), (922, 520)], (255, 255, 255), 10)
    # tray base the dome sits on
    c.rrect(448, 866, 1016, 912, 22, TEAL_D, w=8)
    c.line([(478, 882), (986, 882)], (120, 205, 200), 8)


def clock(c):
    """The frantic alarm clock, drawn on its own layer and leaned
    toward the dome (clockwise) so the whole body throws itself at it."""
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    k = Canvas(layer)
    cx, cy, r = 196, 588, 142
    # legs: one planted, one raised mid-stomp
    k.line([(150, 712), (128, 806)], INK, 17)
    k.line([(248, 706), (312, 764), (296, 822)], INK, 17)
    k.ellipse(82, 798, 178, 840, RED_D, w=7)          # planted shoe
    k.ellipse(252, 812, 348, 854, RED_D, w=7)         # stomping shoe
    # bell stalks + bells + hammer
    k.line([(118, 478), (92, 424)], INK, 13)
    k.line([(276, 478), (302, 424)], INK, 13)
    k.d.pieslice(box(16, 338, 164, 448), 180, 360, fill=GOLD,
                 outline=INK, width=sc(8))
    k.line([(16, 404), (164, 404)], INK, 8)
    k.d.pieslice(box(232, 338, 380, 448), 180, 360, fill=GOLD,
                 outline=INK, width=sc(8))
    k.line([(232, 404), (380, 404)], INK, 8)
    k.line([(cx, 452), (cx, 402)], INK, 11)
    k.circle(cx, 392, 19, RED, w=7)
    # body + face
    k.circle(cx, cy, r, RED, w=10)
    k.circle(cx, cy, r - 27, CREAM, w=7)
    for i in range(12):                               # dot ticks, no numerals
        a = math.pi * i / 6
        d = r - 48
        k.circle(cx + d * math.sin(a), cy - d * math.cos(a),
                 8 if i % 3 == 0 else 5, INK, outline=None)
    # hands (short, so the face stays readable)
    k.line([(cx, cy), (cx + 29, cy + 17)], INK, 11)
    k.line([(cx, cy), (cx - 17, cy - 27)], INK, 11)
    k.circle(cx, cy, 11, RED_D, w=5)
    # bulging eyes staring at the cat
    k.ellipse(118, 516, 182, 592, (255, 255, 255), w=7)
    k.ellipse(214, 516, 278, 592, (255, 255, 255), w=7)
    k.circle(162, 548, 13, INK, outline=None)
    k.circle(258, 548, 13, INK, outline=None)
    k.circle(167, 542, 4, (255, 255, 255), outline=None)
    k.circle(263, 542, 4, (255, 255, 255), outline=None)
    # strained brows, inner ends down
    k.line([(116, 500), (178, 524)], INK, 13)
    k.line([(280, 500), (218, 524)], INK, 13)
    # screaming open mouth with tongue
    k.ellipse(158, 616, 238, 706, (120, 26, 30), w=8)
    k.d.pieslice(box(168, 648, 228, 700), 0, 180, fill=(244, 120, 130))
    k.d.pieslice(box(166, 618, 230, 652), 180, 360, fill=(255, 255, 255))
    # flushed cheeks
    k.ellipse(96, 600, 150, 634, (250, 150, 130), outline=None)
    k.ellipse(246, 600, 300, 634, (250, 150, 130), outline=None)
    leaned = layer.rotate(-9, resample=Image.BICUBIC,
                          center=(sc(cx), sc(cy)))
    c.img.alpha_composite(leaned)


def arms_and_props(c):
    # left arm up, clashing a pair of cymbals
    c.line([(84, 606), (46, 500), (62, 412)], INK, 17)
    c.circle(64, 406, 17, RED, w=6)                    # glove hand
    for (cx, cy, ang) in ((58, 356, -18), (96, 278, 14)):
        disc = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        dc = Canvas(disc)
        dc.ellipse(cx - 72, cy - 26, cx + 72, cy + 26, GOLD, w=7)
        dc.ellipse(cx - 30, cy - 13, cx + 30, cy + 13, (255, 222, 120),
                   outline=None)
        dc.circle(cx, cy, 10, RED_D, w=4)
        c.img.alpha_composite(disc.rotate(ang, resample=Image.BICUBIC,
                                          center=(sc(cx), sc(cy))))
    # clash starburst between the cymbals
    star(c, 88, 320, 30, GOLD)
    # right arm thrusting the megaphone at the dome
    c.line([(322, 618), (352, 572), (338, 538)], INK, 17)
    # megaphone cone, angled up toward the dome's shoulder
    c.poly([(314, 498), (410, 412), (448, 532), (334, 560)], RED, w=8)
    c.poly([(358, 462), (390, 436), (414, 544), (376, 552)],
           (255, 243, 214), outline=None)
    c.d.ellipse(box(390, 406, 462, 538), fill=(255, 243, 214),
                outline=INK, width=sc(8))
    c.d.ellipse(box(410, 432, 448, 512), fill=RED_D, outline=None)
    c.line([(328, 560), (314, 600)], INK, 13)          # handle
    c.circle(330, 540, 18, RED, w=6)                   # glove hand


def star(c, cx, cy, r, fill):
    seq = []
    for i in range(16):
        a = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        seq.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    c.poly(seq, fill, w=5)


def sound_and_sweat(c):
    # shout arcs travelling from the megaphone mouth to the dome...
    for r, col in ((34, RED), (62, (240, 120, 40))):
        c.arc(426 - r, 472 - r, 426 + r, 472 + r, -50, 36, col, 11)
    # ...impact starburst where they hit the glass...
    star(c, 500, 462, 30, GOLD)
    # ...and deflected arcs bouncing back up-left, away from the cat
    for r in (64, 104, 144):
        c.arc(500 - r, 462 - r, 500 + r, 462 + r, 196, 262,
              (90, 160, 200), 10)
    # cymbal clang arcs, also dying before the dome
    for r in (44, 76):
        c.arc(140 - r, 322 - r, 140 + r, 322 + r, -46, 30,
              (240, 160, 50), 9)
    # bell shake arcs
    for (x0, y0, x1, y1, a0, a1) in ((6, 330, 120, 444, 140, 235),
                                      (286, 330, 400, 444, 305, 40)):
        c.arc(x0, y0, x1, y1, a0, a1, INK, 8)
    # sweat flying off the clock
    for x, y, s, flip in ((66, 300, 20, -1), (330, 300, 22, 1),
                          (356, 322, 17, 1), (40, 520, 16, -1),
                          (250, 252, 18, 1)):
        c.poly([(x, y - s * 1.5), (x + s * 0.75 * flip, y + s * 0.6),
                (x - s * 0.75 * flip, y + s * 0.6)], SWEAT, w=5)
        c.circle(x, y + s * 0.35, s * 0.62, SWEAT, outline=None)
    # dust puffs at the stomping feet
    for x, y, r in ((110, 852, 26), (168, 862, 18), (330, 866, 24),
                     (392, 856, 16)):
        c.circle(x, y, r, (243, 226, 196), outline=None)


def main():
    img = Image.new("RGBA", (W, W), CREAM + (255,))
    c = Canvas(img)
    background(c)
    cat_and_cushion(c)
    dream_bubble(c)
    dome(c)                 # glass over cat + bubble
    clock(c)
    arms_and_props(c)
    sound_and_sweat(c)
    img.convert("RGB").resize((1024, 1024), Image.LANCZOS).save(
        OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
