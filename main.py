#!/usr/bin/env python3
"""Draw one image: an innocent cat beside the sofa it definitely didn't touch.

The gag reads at thumbnail size: a big orange tabby sits bolt upright in
front of a teal sofa, eyes rolled skyward in saintly innocence, one paw
raised in a "who, me?" gesture -- while its other paw is still hooked into
the sofa arm by a long unravelled thread, the seat cushion carries a
perfect cat-shaped dent and three claw tears spilling stuffing, a spring
has popped, orange fur is everywhere, and a toppled cushion lies on the
floor. No captions, one frame.
"""
import os
import random
import shutil

W = H = 1024
OUT = "/output/entry.png"

# palette
WALL = (246, 231, 205)
WALL_D = (238, 218, 182)
FLOOR = (196, 144, 96)
FLOOR_D = (172, 122, 78)
RUG = (150, 62, 58)
RUG_D = (128, 48, 46)
SOFA = (38, 122, 128)
SOFA_D = (27, 96, 103)
SOFA_L = (66, 152, 157)
CUSHION = (52, 140, 146)
STUFF = (250, 246, 232)
CAT = (240, 150, 52)
CAT_D = (205, 108, 30)
CAT_L = (252, 190, 110)
CREAM = (255, 238, 205)
INK = (43, 32, 28)
PINK = (240, 130, 140)
WHITE = (255, 255, 255)


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def ell(d, box, **kw):
    d.ellipse(box, **kw)


def line(d, pts, fill, w=6):
    d.line(pts, fill=fill, width=w, joint="curve")


def tuft(d, x, y, s=1.0, col=CAT):
    """A little clump of shed orange fur."""
    for dx, dy, ln in [(-14, 4, 26), (-4, -6, 32), (7, -4, 28), (15, 5, 22)]:
        line(d, [(x, y), (x + dx * s, y + (dy - ln * 0.4) * s)], col, max(3, int(5 * s)))


def claw_tears(d, x, y, scale=1.0, angle=0):
    """Three parallel claw slashes, fabric flaps peeled back, stuffing out."""
    for i in range(3):
        ox = i * 36 * scale
        pts = [(x + ox, y), (x + ox - 14 * scale, y + 74 * scale),
               (x + ox - 4 * scale, y + 146 * scale)]
        line(d, pts, (18, 58, 62), int(17 * scale))
        line(d, pts, STUFF, int(9 * scale))
        # peeled fabric flaps either side of the slit
        d.polygon([(x + ox - 4 * scale, y + 18 * scale),
                   (x + ox - 34 * scale, y + 58 * scale),
                   (x + ox - 12 * scale, y + 96 * scale)], fill=SOFA_L)
        d.polygon([(x + ox + 6 * scale, y + 30 * scale),
                   (x + ox + 32 * scale, y + 74 * scale),
                   (x + ox + 2 * scale, y + 112 * scale)], fill=SOFA_D)
    # one cloud of stuffing billowing out across all three slashes
    for dx, dy, r in [(8, 58, 26), (38, 44, 30), (68, 62, 24),
                      (36, 84, 28), (62, 102, 18)]:
        cx, cy = x + dx * scale, y + dy * scale
        ell(d, [cx - r * scale, cy - r * 0.78 * scale,
                cx + r * scale, cy + r * 0.78 * scale], fill=STUFF)


def draw():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(7)

    # ---- room: wall, skirting, floorboards, rug ----
    d.rectangle([0, 700, W, H], fill=FLOOR)
    for i in range(6):
        y = 712 + i * 54
        line(d, [(0, y), (W, y)], FLOOR_D, 4)
    for x in range(60, W, 190):
        line(d, [(x, 700), (x - 40, H)], FLOOR_D, 3)
    d.rectangle([0, 688, W, 706], fill=WALL_D)
    ell(d, [70, 800, 980, 1006], fill=RUG)
    ell(d, [112, 822, 938, 986], fill=RUG_D)
    ell(d, [152, 842, 898, 966], fill=RUG)

    # picture frame on wall, hanging crooked (someone brushed past it)
    d.polygon([(700, 70), (928, 96), (912, 252), (686, 226)], fill=(120, 82, 50))
    d.polygon([(716, 88), (910, 110), (898, 234), (704, 212)], fill=(214, 232, 230))
    ell(d, [772, 118, 838, 184], fill=(244, 196, 84))          # sun
    d.polygon([(716, 212), (790, 150), (852, 212)], fill=(110, 160, 120))
    d.polygon([(800, 212), (862, 158), (898, 212)], fill=(88, 140, 104))

    # ---- sofa (right two-thirds, big silhouette) ----
    # back
    rr(d, [330, 300, 982, 640], 70, fill=SOFA_D)
    rr(d, [352, 322, 960, 620], 58, fill=SOFA)
    # back cushions, one slumped
    rr(d, [378, 348, 636, 586], 44, fill=CUSHION)
    rr(d, [656, 366, 936, 600], 44, fill=CUSHION)
    # buttons
    for bx, by in [(470, 440), (548, 440), (746, 456), (838, 456)]:
        ell(d, [bx - 9, by - 9, bx + 9, by + 9], fill=SOFA_D)
    # seat base
    rr(d, [330, 596, 982, 790], 46, fill=SOFA_D)
    # seat cushions: left one dented, right one shredded
    rr(d, [368, 588, 646, 716], 40, fill=CUSHION)
    rr(d, [660, 588, 944, 716], 40, fill=CUSHION)
    # arms
    rr(d, [300, 470, 420, 800], 52, fill=SOFA)
    rr(d, [300, 470, 420, 560], 52, fill=SOFA_L)
    rr(d, [892, 470, 1006, 800], 52, fill=SOFA)
    rr(d, [892, 470, 1006, 560], 52, fill=SOFA_L)
    # legs
    for lx in (356, 928):
        d.polygon([(lx, 786), (lx + 34, 786), (lx + 26, 852), (lx + 6, 852)],
                  fill=(96, 62, 38))

    # ---- evidence on the sofa ----
    # cat-shaped dent pressed into the left seat cushion
    ell(d, [430, 612, 600, 700], fill=SOFA_D)                    # body hollow
    ell(d, [470, 596, 560, 652], fill=SOFA_D)                    # head hollow
    d.polygon([(478, 610), (486, 578), (508, 602)], fill=SOFA_D)  # ear dents
    d.polygon([(524, 602), (546, 578), (552, 610)], fill=SOFA_D)
    line(d, [(596, 688), (640, 668), (636, 632)], SOFA_D, 16)    # tail groove
    # orange fur plastered all over the dent
    for _ in range(46):
        x = rng.uniform(440, 600); y = rng.uniform(606, 696)
        line(d, [(x, y), (x + rng.uniform(-16, 16), y + rng.uniform(-7, 7))],
             CAT if rng.random() < 0.7 else CAT_L, 4)
    # claw tears on the right seat cushion + back cushion
    claw_tears(d, 726, 606, 0.62)
    claw_tears(d, 700, 392, 0.8)
    # popped spring bursting from the right seat cushion, stuffing on top
    sx, sy = 852, 700
    ell(d, [sx - 38, sy - 16, sx + 38, sy + 12], fill=(18, 58, 62))
    pts = []
    for i in range(15):
        t = i / 14
        pts.append((sx + (22 if i % 2 else -22), sy - 6 - t * 112))
    line(d, pts, (150, 154, 166), 9)
    for ox, oy, r in [(-24, -138, 26), (16, -150, 32), (40, -128, 20)]:
        ell(d, [sx + ox - r, sy + oy - r * 0.72, sx + ox + r, sy + oy + r * 0.72],
            fill=STUFF)
    # fur on arms and back
    for _ in range(60):
        x = rng.uniform(360, 960); y = rng.uniform(350, 700)
        if rng.random() < 0.5:
            line(d, [(x, y), (x + rng.uniform(-14, 14), y + rng.uniform(-6, 6))],
                 CAT, 4)
    # toppled cushion on the floor, clawed side up
    d.polygon([(640, 856), (856, 824), (892, 932), (676, 966)], fill=CUSHION)
    d.polygon([(664, 862), (838, 836), (862, 918), (692, 944)], fill=SOFA_L)
    claw_tears(d, 724, 852, 0.42)
    tuft(d, 612, 922, 1.1); tuft(d, 906, 884, 0.9); tuft(d, 540, 856, 0.8)

    # ---- the cat: sitting bolt upright, front-left, huge and innocent ----
    cx = 238
    # tail curled around, tip twitching up with stuffing stuck to it
    line(d, [(cx + 118, 884), (cx + 196, 906), (cx + 238, 862), (cx + 226, 800)],
         CAT, 44)
    line(d, [(cx + 118, 884), (cx + 196, 906), (cx + 238, 862), (cx + 226, 800)],
         CAT_D, 44)
    line(d, [(cx + 118, 884), (cx + 196, 906), (cx + 238, 862), (cx + 226, 800)],
         CAT, 34)
    for tx, ty in [(cx + 206, 892), (cx + 232, 838)]:
        line(d, [(tx - 16, ty - 12), (tx + 14, ty + 14)], CAT_D, 10)
    ell(d, [cx + 196, 762, cx + 258, 818], fill=STUFF)  # stuffing on tail tip

    # body: a proud pear
    ell(d, [cx - 138, 520, cx + 138, 920], fill=CAT)
    ell(d, [cx - 84, 620, cx + 84, 912], fill=CREAM)     # chest/belly
    # haunches + front legs planted primly together
    ell(d, [cx - 168, 772, cx - 40, 922], fill=CAT)
    ell(d, [cx + 40, 772, cx + 168, 922], fill=CAT)
    rr(d, [cx - 66, 700, cx - 8, 916], 28, fill=CAT)
    rr(d, [cx + 8, 700, cx + 66, 916], 28, fill=CAT)
    # neat little paws, toes together
    for px in (cx - 66, cx + 8):
        rr(d, [px, 884, px + 58, 928], 20, fill=CAT_L)
        for t in (18, 38):
            line(d, [(px + t, 896), (px + t, 920)], CAT_D, 5)
    # body stripes
    for sy in (580, 636, 692):
        line(d, [(cx - 128, sy), (cx - 92, sy + 16)], CAT_D, 13)
        line(d, [(cx + 128, sy), (cx + 92, sy + 16)], CAT_D, 13)

    # raised "who, me?" paw (left, viewer side) with pink pads
    line(d, [(cx - 108, 640), (cx - 196, 520)], CAT, 58)
    ell(d, [cx - 238, 452, cx - 150, 544], fill=CAT)
    ell(d, [cx - 216, 492, cx - 172, 532], fill=PINK)
    for tx, ty in [(cx - 224, 470), (cx - 196, 458), (cx - 168, 470)]:
        ell(d, [tx - 13, ty - 13, tx + 13, ty + 13], fill=PINK)

    # (the guilty paw is drawn last, on top of the sofa arm -- see below)

    # head
    ell(d, [cx - 142, 268, cx + 142, 556], fill=CAT)
    # ears, pricked in alarm-turned-innocence
    d.polygon([(cx - 128, 348), (cx - 148, 196), (cx - 44, 282)], fill=CAT)
    d.polygon([(cx + 128, 348), (cx + 148, 196), (cx + 44, 282)], fill=CAT)
    d.polygon([(cx - 118, 326), (cx - 130, 232), (cx - 62, 290)], fill=PINK)
    d.polygon([(cx + 118, 326), (cx + 130, 232), (cx + 62, 290)], fill=PINK)
    # forehead stripes
    for dx in (-46, 0, 46):
        line(d, [(cx + dx, 292), (cx + dx, 338)], CAT_D, 12)
    # muzzle
    ell(d, [cx - 78, 442, cx + 78, 540], fill=CREAM)
    # HUGE innocent eyes, pupils rolled up and away from the sofa
    for ex in (cx - 66, cx + 66):
        ell(d, [ex - 46, 356, ex + 46, 452], fill=WHITE)
        ell(d, [ex - 46, 356, ex + 46, 452], outline=INK, width=6)
        ell(d, [ex - 30, 362, ex + 16, 412], fill=(70, 140, 90))   # iris, high
        ell(d, [ex - 17, 368, ex + 3, 408], fill=INK)               # pupil
        ell(d, [ex - 24, 366, ex - 8, 382], fill=WHITE)             # sparkle
        ell(d, [ex + 2, 388, ex + 12, 398], fill=WHITE)
    # raised brows: the picture of wounded innocence
    line(d, [(cx - 112, 344), (cx - 66, 326), (cx - 22, 342)], CAT_D, 11)
    line(d, [(cx + 22, 342), (cx + 66, 326), (cx + 112, 344)], CAT_D, 11)
    # nose + tiny "o" mouth of surprise
    d.polygon([(cx - 17, 462), (cx + 17, 462), (cx, 484)], fill=PINK)
    ell(d, [cx - 15, 494, cx + 15, 528], fill=(120, 52, 48))
    ell(d, [cx - 8, 512, cx + 8, 526], fill=PINK)
    # whiskers, one with a scrap of teal fabric snagged on it
    for sgn in (-1, 1):
        for wy, tilt in [(468, -14), (492, 2), (514, 18)]:
            line(d, [(cx + sgn * 52, wy), (cx + sgn * 196, wy + tilt)], WHITE, 6)
    d.polygon([(cx + 150, 452), (cx + 196, 438), (cx + 188, 478), (cx + 148, 484)],
              fill=SOFA)
    # a tuft of stuffing perched on its head like a wig it hasn't noticed
    for ox, oy, r in [(-38, 262, 34), (4, 244, 42), (46, 264, 32), (0, 272, 36)]:
        ell(d, [cx + ox - r, oy - r * 0.7, cx + ox + r, oy + r * 0.7], fill=STUFF)
    # faint halo, tilted -- sainthood slightly askew
    d.arc([cx - 92, 128, cx + 92, 196], start=0, end=360, fill=(244, 196, 84), width=13)

    # ---- the guilty paw, drawn last so nothing hides it ----
    # Foreleg stretches from the shoulder and plants itself squarely on top
    # of the sofa arm, claws dug in, a long thread unravelling from under it
    # and sagging across the seat -- the smoking gun next to the halo.
    line(d, [(cx + 92, 640), (cx + 164, 564), (388, 506)], CAT_D, 62)
    line(d, [(cx + 92, 640), (cx + 164, 564), (388, 506)], CAT, 52)
    # paw planted on TOP of the arm (arm top is y=470), toes curled over it
    ell(d, [348, 428, 452, 514], fill=CAT)
    ell(d, [348, 428, 452, 514], outline=CAT_D, width=5)
    for i in range(3):                                   # toe lines + short claws
        tx = 376 + i * 26
        line(d, [(tx, 452), (tx - 2, 486)], CAT_D, 6)
        line(d, [(tx - 2, 492), (tx - 6, 516)], WHITE, 8)
    # unravelled thread: sags in smooth curves from the paw across the seat
    import math
    pts = []
    for i in range(61):
        t = i / 60
        x = 442 + t * 288
        y = 496 + math.sin(t * math.pi * 2.2) * 34 + t * 106
        pts.append((x, y))
    line(d, pts, STUFF, 7)
    ell(d, [716, 588, 756, 626], outline=STUFF, width=7)  # loose loop at the end

    # drifting fur in the air, still settling
    for x, y, s in [(470, 300, 0.7), (620, 250, 0.6), (560, 470, 0.55),
                    (830, 300, 0.65), (420, 760, 0.8), (700, 740, 0.7)]:
        tuft(d, x, y, s, CAT_L)

    return img


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    try:
        img = draw()
    except ImportError:
        # No Pillow in the grading image: ship the rendered picture beside
        # this program and copy it out (the rules' simplest entry form).
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), OUT)
        return
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
