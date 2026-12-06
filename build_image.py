#!/usr/bin/env python3
"""Build entry.png: a 1024x1024 front-page infographic summing up
Monday 7 Dec 2026 world news. Drawn with PIL only; deterministic
(no timestamps, no randomness).

STATUS: skeleton — STORIES is empty on purpose. Monday 7 December 2026
(UTC) had not started when this skeleton was prepared (Sunday 6 Dec
2026, 23:47 WIB / 16:47 UTC), so no 7 December-dated stories exist
yet and none may be invented. To finish the entry on 7 December:
  1. Research the day's news from at least two independent sources.
  2. Fill stories.json (6 stories, each with source + date, headline,
     1-2 sentence summary) — every story must be dated 7 Dec 2026
     or clearly labelled background.
  3. Run `python3 build_image.py` to render entry.png.
  4. Run `python3 main.py` twice and confirm identical bytes.

What is already knowable about Monday 7 December 2026 (scheduled
events and stories developing late on 6 Dec — leads to check in the
morning, NOT stories yet; verify each against fresh reporting):
  - UN Human Rights Council 40th special session on Rohingya rights
    in Myanmar, Geneva, 2pm CET — follows the ICJ's 19 Nov ruling
    that Myanmar breached the Genocide Convention.
    Sources: UN Geneva press release, TBS News.
  - UN Water Conference 2026 flag-raising ceremony; UN General
    Assembly 47th plenary; Security Council on Myanmar / protection
    of civilians. Source: UN Web TV schedule for 7 Dec 2026.
  - Berlin: Germany's Finance Minister Lars Klingbeil hosts finance
    ministers from Estonia, France, Luxembourg and Portugal on
    mobilising private capital for investment in Europe, 13:30 GMT.
    Source: Reuters diary via Devdiscourse.
  - Markets: China November FX reserves data; Hang Seng quarterly
    review takes effect; Eurozone revised Q3 GDP; Bank of England
    Governor Bailey speech; US exchanges begin 23-hour trading.
    Source: KuCoin market-events roundup, 6 Dec.
  - Gambia presidential election: 1.1m voted on Saturday 5 Dec;
    results due Sunday night (6 Dec) — the outcome lands as
    7 Dec news. Sources: Reuters, AP.
  - Israel: Gadi Eisenkot's deadline to form a government expires
    midnight Sunday 6 Dec (Israel time), or he asks for a 14-day
    extension. Sources: NYT, AP.
  - Reko Diq mining attack, Pakistan: 8 hostages killed, 1,000+
    employees rescued (6 Dec). Strait of Hormuz: Iran claims five
    oil tankers on fire (6 Dec). Sources: horizonapp.link roundup,
    ZBC Sairbeen, 6 Dec.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 22, 30)
RED = (178, 34, 34)
NAVY = (16, 42, 67)
GOLD = (232, 190, 90)
GREY = (90, 90, 88)
PANEL = (255, 253, 246)
LINE = (200, 192, 175)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def load_stories():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "stories.json"), encoding="utf-8") as f:
        data = json.load(f)
    stories = []
    for s in data["stories"]:
        if not s.get("headline"):
            continue
        stories.append((s["number"], s["source_date"], s["headline"], s["body"]))
    return stories


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    stories = load_stories()
    if len(stories) < 6:
        print("stories.json has %d filled stories (need 6) — "
              "Monday 7 Dec 2026 news is not in yet; see README.md"
              % len(stories), file=sys.stderr)
        return 1
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 48

    # ---- masthead ----
    y = 32
    d.text((M, y), "THE WORLD IN ONE IMAGE", font=font(SERIF_B, 56), fill=INK)
    y += 72
    d.line([(M, y), (W - M, y)], fill=RED, width=5)
    y += 12
    d.text((M, y), "MONDAY  \u00b7  7 DECEMBER 2026", font=font(SANS_B, 26), fill=RED)
    d.text((W - M - d.textlength("6 STORIES  \u00b7  ONE DAY", font=font(SANS_B, 26)), y),
           "6 STORIES  \u00b7  ONE DAY", font=font(SANS_B, 26), fill=GREY)
    y += 44
    d.line([(M, y), (W - M, y)], fill=INK, width=2)
    y += 22

    # ---- lead story (full-width navy panel) ----
    num, src, head, body = stories[0]
    lead_h = 244
    d.rectangle([M, y, W - M, y + lead_h], fill=NAVY)
    x = M + 28
    ly = y + 20
    d.text((x, ly), num + "  \u2014  THE LEAD", font=font(SANS_B, 23), fill=GOLD)
    ly += 34
    for line in wrap(d, head, font(SERIF_B, 40), W - 2 * M - 56):
        d.text((x, ly), line, font=font(SERIF_B, 40), fill=(255, 253, 246))
        ly += 48
    for line in wrap(d, body, font(SANS, 24), W - 2 * M - 56):
        d.text((x, ly), line, font=font(SANS, 24), fill=(220, 224, 232))
        ly += 32
    d.text((x, ly + 2), src, font=font(SANS_B, 20), fill=GOLD)
    y += lead_h + 24

    # ---- remaining stories (2 columns x 3 rows) ----
    cols = 2
    cw = (W - 2 * M - 24) // cols
    ch = 168
    for i, (num, src, head, body) in enumerate(stories[1:]):
        r, c = divmod(i, cols)
        bx = M + c * (cw + 24)
        by = y + r * (ch + 20)
        d.rectangle([bx, by, bx + cw, by + ch], fill=PANEL, outline=LINE, width=2)
        tx = bx + 20
        ty = by + 14
        d.text((tx, ty), num + "  \u00b7  " + src, font=font(SANS_B, 19), fill=RED)
        ty += 30
        for line in wrap(d, head, font(SANS_B, 27), cw - 40):
            d.text((tx, ty), line, font=font(SANS_B, 27), fill=INK)
            ty += 33
        for line in wrap(d, body, font(SANS, 21), cw - 40):
            d.text((tx, ty), line, font=font(SANS, 21), fill=GREY)
            ty += 27

    img.save("entry.png", optimize=True)
    print("wrote entry.png (%d bytes)" % os.path.getsize("entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
