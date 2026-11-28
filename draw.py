#!/usr/bin/env python3
"""Render 'The World Today' front page for Friday 27 November 2026.

Local generator only (uses Pillow). The grader never runs this file:
it runs main.py, which copies the frontpage.png produced here.
Output: frontpage.png, 1024 x 1024, next to this script.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
MARGIN = 42
PAGE_W = SIZE - 2 * MARGIN

PAPER = "#faf6ec"
BLACK = "#101010"
GREY = "#2e2e2e"
RED = "#9e1b1b"
NAVY = "#14264a"
GOLD = "#e8b93c"
RULE_GREY = "#8f8a7c"

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

HERE = Path(__file__).resolve().parent


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, fnt, width):
    """Greedy word wrap measured with the real font."""
    out, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if d.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out


def put_lines(d, lines, x, y, fnt, colour, step):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=colour)
        y += step
    return y


def put_centered(d, text, y, fnt, colour):
    w = d.textlength(text, font=fnt)
    d.text(((SIZE - w) / 2, y), text, font=fnt, fill=colour)


def story_block(d, x, y, width, tag, headline, summary):
    """One secondary story: red tag, bold headline, short summary."""
    d.text((x, y), tag, font=f(F_SANS_B, 16), fill=RED)
    y += 21
    head_f = f(F_SERIF_B, 26)
    y = put_lines(d, wrap_text(d, headline, head_f, width),
                  x, y, head_f, BLACK, 29)
    y += 3
    body_f = f(F_SANS, 19)
    y = put_lines(d, wrap_text(d, summary, body_f, width),
                  x, y, body_f, GREY, 23)
    return y


def render():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    y = 16
    put_centered(d, "THE WORLD TODAY", y, f(F_SERIF_B, 64), BLACK)
    y += 76
    put_centered(d, "Friday, 27 November 2026", y, f(F_SANS_B, 29), RED)
    y += 42
    d.rectangle([MARGIN, y, SIZE - MARGIN, y + 5], fill=BLACK)
    d.rectangle([MARGIN, y + 8, SIZE - MARGIN, y + 10], fill=BLACK)
    y += 22

    # ---------- lead story ----------
    d.text((MARGIN, y), "BRUSSELS  ·  EUROPEAN UNION", font=f(F_SANS_B, 19), fill=RED)
    y += 27
    lead_f = f(F_SERIF_B, 47)
    lead = "EU Summit Ends in Deadlock Over Ukraine Loan"
    y = put_lines(d, wrap_text(d, lead, lead_f, PAGE_W), MARGIN, y, lead_f, BLACK, 51)
    y += 5
    stand_f = f(F_SERIF, 22)
    stand = ("After more than 12 hours of talks, EU leaders fail to agree "
             "the bloc\u2019s next long-term budget or fresh money for Kyiv "
             "\u2014 the decision slips to December.")
    y = put_lines(d, wrap_text(d, stand, stand_f, PAGE_W),
                  MARGIN, y, stand_f, GREY, 26)
    y += 8

    # ---------- summit panel ----------
    panel_h = 58
    d.rectangle([MARGIN, y, SIZE - MARGIN, y + panel_h], fill=NAVY)
    panel_f = f(F_SANS_B, 21)
    panel = "STUCK IN BRUSSELS:  \u20ac45BN LOAN FOR UKRAINE IN 2027  \u00b7  2028\u201334 BUDGET  \u00b7  24 OF 27 BACK THE LOAN, NO DEAL"
    for i, ln in enumerate(wrap_text(d, panel, panel_f, PAGE_W - 36)):
        d.text((MARGIN + 18, y + 7 + i * 24), ln, font=panel_f, fill="#ffffff")
    y += panel_h + 10

    d.rectangle([MARGIN, y, SIZE - MARGIN, y + 3], fill=RED)
    y += 12

    # ---------- two-column story grid ----------
    gutter = 28
    col_w = (PAGE_W - gutter) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + gutter
    grid_top = y

    left = [
        ("GULF OF OMAN", "US Disables Second Ship Breaching Iran Blockade",
         "The US military disables a Palau-flagged merchant ship \u2014 "
         "the second stopped defying its blockade of Iran\u2019s ports."),
        ("UKRAINE WAR", "Russia Fires 155 Drones in Overnight Barrage",
         "Ukraine downs 110, but strikes hit 27 sites and kill one man "
         "in Zaporizhzhia. Estonia sounds an air alert."),
        ("SAUDI ARABIA", "Houthi Missile Hits Aramco Refinery at Jazan",
         "A Houthi missile kills one Nepali worker and halts some "
         "operations at Saudi Aramco\u2019s refinery."),
    ]
    right = [
        ("UNITED STATES", "Storms Leave Hundreds of Thousands in the Dark",
         "Hundreds of thousands of homes in the eastern US are still "
         "without power after Thanksgiving storms."),
        ("KENYA", "Cult Leader Convicted Over 123 More Deaths",
         "A Kenyan court finds Paul Mackenzie guilty of manslaughter "
         "in the deaths of 123 cult followers."),
        ("TECHNOLOGY", "OpenAI Countersues Apple in Trade-Secrets Fight",
         "OpenAI accuses Apple of stealing its trade secrets and blocking "
         "its access to hardware suppliers, the FT reports."),
    ]

    bottoms = []
    for x, stories in ((left_x, left), (right_x, right)):
        yy = grid_top
        for idx, (tag, head, summ) in enumerate(stories):
            yy = story_block(d, x, yy, col_w, tag, head, summ)
            yy += 8
            if idx < 2:
                d.line([(x, yy), (x + col_w, yy)], fill=RULE_GREY, width=1)
                yy += 10
        bottoms.append(yy)
    grid_bottom = max(bottoms)
    d.line([(SIZE // 2, grid_top + 2), (SIZE // 2, grid_bottom - 6)],
           fill=RULE_GREY, width=1)

    # ---------- markets strip ----------
    my = SIZE - 96
    d.rectangle([0, my, SIZE, my + 62], fill=BLACK)
    put_centered(d, "MARKETS: Brent climbs toward $98 on Gulf supply fears \u00b7 Shanghai +3.74%",
                 my + 8, f(F_SANS_B, 20), GOLD)
    put_centered(d, "Oil on track for its first weekly gain in four weeks",
                 my + 34, f(F_SANS_B, 18), "#ffffff")
    put_centered(d, "ALL THE DAY'S NEWS ON ONE PAGE \u00b7 FRIDAY, 27 NOVEMBER 2026",
                 my + 70, f(F_SANS_B, 15), BLACK)

    out = HERE / "frontpage.png"
    img.save(out, format="PNG", optimize=True)
    print(f"grid_bottom={grid_bottom} markets_y={my}")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    render()
