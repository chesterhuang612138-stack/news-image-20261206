#!/usr/bin/env python3
"""make.fun bounty: Sum up 6 December 2026 world news in one image.
Generates a newspaper front-page style image from real news of the day.
Sources: Reuters/AP/WSJ/BLS/CME FedWatch/NYT/Xinhua via morning briefing 2026-12-06.
No events are invented.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1240, 2340  # A4-ish portrait
BG = (250, 248, 242)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (110, 110, 110)
RULE = (180, 175, 165)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()

def wrap(text, f, width):
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=width) or [""])
    return lines

def draw_wrapped(x, y, text, f, fill, width, leading):
    for line in wrap(text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y

M = 70
y = 55
d.text((M, y), "THE WORLD IN ONE PAGE", font=font(26), fill=RED)
d.text((W - M - 330, y), "SUNDAY, 6 DECEMBER 2026", font=font(26), fill=INK)
y += 40
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 22
y = draw_wrapped(M, y, "AI Rout Sinks Markets as Fed Week Begins", font(56, True), INK, 30, 66)
y += 6
y = draw_wrapped(M, y, "Nvidia misses its 10-Q deadline for the first time since 2006; Nasdaq falls 2.37% and the S&P 500 drops below its 200-day average ahead of the December 8-9 FOMC meeting.",
                 font(28), (60, 60, 60), 62, 40)
y += 18
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 18

# market box
box_h = 300
d.rectangle([M, y, W - M, y + box_h], outline=RULE, width=2)
d.text((M + 25, y + 18), "MARKETS  |  FRIDAY CLOSE, 4 DEC", font=font(24, True), fill=RED)
rows = [
    ("S&P 500", "7,297.07", "-1.47%"),
    ("Nasdaq", "24,186.78", "-2.37%"),
    ("Dow Jones", "50,760.79", "-0.77%"),
    ("Nvidia", "$138.81", "-7.81%"),
    ("Bitcoin", "~$44,341", "-25% in 5 days"),
    ("10-yr yield", "~5.01%", "VIX 21.67"),
]
yy = y + 58
for name, val, chg in rows:
    d.text((M + 25, yy), name, font=font(26), fill=INK)
    d.text((M + 330, yy), val, font=font(26, True), fill=INK)
    d.text((M + 560, yy), chg, font=font(26), fill=RED if chg.startswith("-") else INK)
    yy += 40
# second column of rows: split into two columns visually by re-drawing? keep single column but compact
y += box_h + 22


# --- visual: market moves bar chart (real Friday closes) ---
d.text((M, y), "FRIDAY'S ROUT, IN ONE LOOK", font=font(26, True), fill=RED)
y += 38
moves = [("Nasdaq", -2.37), ("S&P 500", -1.47), ("Nvidia", -7.81), ("Dow", -0.77), ("Bitcoin 5d", -25.0)]
chart_x0 = M + 150
chart_w = W - M - chart_x0 - 110
for name, val in moves:
    d.text((M, y), name, font=font(24), fill=INK)
    bar_len = int(chart_w * min(abs(val), 25.0) / 25.0)
    d.rectangle([chart_x0, y + 4, chart_x0 + bar_len, y + 26], fill=RED)
    d.text((chart_x0 + bar_len + 12, y), f"{val}%", font=font(24, True), fill=RED)
    y += 40
y += 8
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 18

# --- numbers strip ---
d.rectangle([M, y, W - M, y + 64], fill=(20, 20, 20))
d.text((M + 25, y + 18), "UNEMPLOYMENT 4.0%   FED HIKE ODDS 91.5%   VIX 21.67   10-YR 5.01%", font=font(22, True), fill=(250, 248, 242))
y += 64 + 22

stories = [
    ("WATCH TUESDAY", "The Federal Reserve meets Dec 8-9 for its final decision of the year. Markets expect a 25bp hike to 4.00-4.25%; the dot plot will set the tone for early 2027.  (CME FedWatch)"),
    ("JOBS MISS", "US nonfarm payrolls fell by 6,000 in November, far below the ~90,000 expected; unemployment rose to 4.0%. Markets now price a 25bp Fed hike on Dec 8-9 at about 91.5%.  (BLS, CME FedWatch)"),
    ("AI UNDER FIRE", "The Wall Street Journal reports OpenAI's annualised revenue is about $50bn, roughly 20% below its internal target, for a second flat month. Congress questioned Nvidia CEO Jensen Huang over Chinese staff.  (WSJ, NYT)"),
    ("MIDDLE EAST", "Israel says an overnight strike killed the head of Hamas's armed wing. In Pakistan, the Reko Diq mine hostage siege ended with 8 hostages killed, including 3 foreign workers.  (Reuters, Xinhua)"),
    ("UKRAINE", "Russian strikes killed 12 people, with missiles aimed at Kyiv and the Kaniv dam, as the war grinds on into winter.  (Reuters)"),
    ("WASHINGTON", "Senator Chuck Schumer announced he will retire in 2028, closing a long chapter in Senate Democratic leadership.  (NYT)"),
    ("CRYPTO SHOCK", "Anthropic published cryptography research warning AI could find new ways to attack current encryption; bitcoin slid in response.  (SimpleLife.news)"),
]
for kicker, body in stories:
    d.text((M, y), kicker, font=font(26, True), fill=RED)
    y += 32
    y = draw_wrapped(M, y, body, font(25), INK, 62, 34)
    y += 10
    d.line([(M, y), (W - M, y)], fill=RULE, width=1)
    y += 10

d.text((M, H - 90), "Sources: Reuters  |  AP  |  WSJ  |  BLS  |  CME FedWatch  |  NYT  |  Xinhua  |  6 Dec 2026", font=font(20), fill=GREY)
d.text((M, H - 58), "One image. One day. All facts checked against reporting of 6 December 2026 - nothing invented.", font=font(20), fill=GREY)

img.save("/home/hatch/workspace/makefun-news-image/entry.png")
print("saved")
