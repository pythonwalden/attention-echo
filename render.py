import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from math import sin, cos, pi

A = np.load("build/attention.npy")
N = A.shape[-1]
S = 3


def pt(x, y):
    return (round(x * S), round(y * S))


def line(points, c, w=1):
    d.line([pt(*p) for p in points], c, max(1, round(w * S)))


def text(x, y, t, size, c="#f2faff"):
    d.text(
        pt(x, y),
        t,
        font=ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", size * S),
        anchor="mm",
        fill=c,
        stroke_width=2,
        stroke_fill=(5, 18, 42, 145),
    )


def dot(p, r, c):
    x, y = p
    d.ellipse([pt(x - r, y - r), pt(x + r, y + r)], c)


def xy(i, r=218):
    return 320 + r * cos(2 * pi * i / N - pi / 2), 267 + r * sin(
        2 * pi * i / N - pi / 2
    )


for k in range(2):
    im = Image.new("RGBA", pt(640, 610))
    d = ImageDraw.Draw(im)
    a = A[k].mean(0)
    for i in range(180):
        line(
            [xy(i * N / 180, 229), xy(i * N / 180, 243 if i % 5 == 0 else 235)],
            (207, 239, 255, 222 if i % 5 == 0 else 140),
            2,
        )
    for j in range(N):
        line([xy(i, 219) for i in np.linspace(j + 0.1, j + 0.9, 24)], "#b9e6ff", 2)
    for j in range(4):
        line(
            [xy(i, 251) for i in np.linspace(j * N / 4 + 0.4, j * N / 4 + 1.45, 36)],
            "#d4efff",
            4,
        )
    for val, i, j in sorted(
        (a[i, j], i, j) for i in range(N) for j in range(N) if i != j
    ):
        if val < 0.005:
            continue
        u = min(1, float(val / 0.32) ** 0.55)
        p, q = np.array(xy(i)), np.array(xy(j))
        h = (p + q) * 0.5
        h = (
            h * 0.52
            + np.array([320, 267]) * 0.48
            + np.array([q[1] - p[1], p[0] - q[0]]) * 0.135
        )
        points = [
            (1 - t) ** 2 * p + 2 * t * (1 - t) * h + t * t * q
            for t in np.linspace(0, 1, 61)
        ]
        col = (164, 222, 255, round(52 + 196 * u)) if u < 0.69 else (244, 250, 255, 250)
        line(points, col, 0.75 + 3 * u)
    for i in range(N):
        dot(xy(i), 10, "#102440")
        dot(xy(i), 7, "#d7ffff")
        if i in [4, 11, 15]:
            dot(xy(i), 10, "#ffe8bb")
        h = float(a[:, i].sum())
        line([xy(i, 184), xy(i, 184 - min(43, h * 11))], "#eefaff", 4)
    text(52, 48, "L0" + str(k + 1), 30)
    text(587, 48, "×02", 28)
    text(320, 565, "B E R T   /   A T T N", 30)
    sh = Image.new("RGBA", im.size, (4, 10, 30, 0))
    sh.putalpha(
        im.getchannel("A")
        .filter(ImageFilter.GaussianBlur(4))
        .point(lambda v: min(230, v * 2))
    )
    Image.alpha_composite(sh, im).resize((960, 915), Image.Resampling.LANCZOS).save(
        "res/drawable-nodpi/layer%d.png" % k
    )
