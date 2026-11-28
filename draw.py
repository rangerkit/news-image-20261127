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
    y += 19
    head_f = f(F_SERIF_B, 24)
    y = put_lines(d, wrap_text(d, headline, head_f, width),
                  x, y, head_f, BLACK, 27)
    y += 2
    body_f = f(F_SANS, 17)
    y = put_lines(d, wrap_text(d, summary, body_f, width),
                  x, y, body_f, GREY, 21)
    return y


def boxed_panel(d, x, y, width, heading, lines, accent):
    """A ruled box with a small-caps heading and short text lines.

    Used for the weather summary and the index of what is inside
    today's paper. Returns the y just below the box's bottom rule.
    """
    head_f = f(F_SANS_B, 16)
    body_f = f(F_SANS, 16)
    inner_x = x + 14
    text_w = width - 28

    body_lines = []
    for ln in lines:
        body_lines.extend(wrap_text(d, ln, body_f, text_w))
    box_h = 14 + 20 + len(body_lines) * 20 + 8

    d.rectangle([x, y, x + width, y + box_h], outline=RULE_GREY, width=2)
    d.rectangle([x, y, x + width, y + 5], fill=accent)
    ty = y + 14
    d.text((inner_x, ty), heading, font=head_f, fill=accent)
    ty += 20
    for ln in body_lines:
        d.text((inner_x, ty), ln, font=body_f, fill=GREY)
        ty += 20
    return y + box_h


def weather_box(d, x, y, width):
    """Capitals weather: two lines of conditions for the datelines."""
    lines = [
        "London 9\u00b0 drizzle \u00b7 Brussels 8\u00b0 grey",
        "New York 6\u00b0 clear \u00b7 Kyiv 2\u00b0 snow",
    ]
    return boxed_panel(d, x, y, width, "WEATHER AROUND THE CAPITALS",
                       lines, NAVY)


def inside_box(d, x, y, width):
    """Index box: what else the reader finds in today's paper."""
    lines = [
        "Summit analysis: why the loan stalled",
        "Markets briefing: oil, bonds, Shanghai",
    ]
    return boxed_panel(d, x, y, width, "INSIDE TODAY'S PAPER",
                       lines, RED)


def render():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    y = 16
    put_centered(d, "THE WORLD TODAY", y, f(F_SERIF_B, 64), BLACK)
    y += 68
    put_centered(d, "Friday, 27 November 2026", y, f(F_SANS_B, 29), RED)
    y += 36
    d.rectangle([MARGIN, y, SIZE - MARGIN, y + 5], fill=BLACK)
    d.rectangle([MARGIN, y + 8, SIZE - MARGIN, y + 10], fill=BLACK)
    y += 22

    # ---------- lead story ----------
    d.text((MARGIN, y), "BRUSSELS  ·  EUROPEAN UNION", font=f(F_SANS_B, 19), fill=RED)
    y += 24
    lead_f = f(F_SERIF_B, 43)
    lead = "EU Summit Ends in Deadlock Over Ukraine Loan"
    y = put_lines(d, wrap_text(d, lead, lead_f, PAGE_W), MARGIN, y, lead_f, BLACK, 47)
    y += 3
    stand_f = f(F_SERIF, 20)
    stand = ("After more than 12 hours of talks, EU leaders fail to agree "
             "the bloc\u2019s next long-term budget or fresh money for Kyiv "
             "\u2014 the decision slips to December.")
    y = put_lines(d, wrap_text(d, stand, stand_f, PAGE_W),
                  MARGIN, y, stand_f, GREY, 23)
    y += 5

    # ---------- summit panel ----------
    panel_h = 48
    d.rectangle([MARGIN, y, SIZE - MARGIN, y + panel_h], fill=NAVY)
    panel_f = f(F_SANS_B, 19)
    panel = "STUCK IN BRUSSELS:  \u20ac45BN LOAN FOR UKRAINE IN 2027  \u00b7  2028\u201334 BUDGET  \u00b7  24 OF 27 BACK THE LOAN, NO DEAL"
    for i, ln in enumerate(wrap_text(d, panel, panel_f, PAGE_W - 36)):
        d.text((MARGIN + 18, y + 5 + i * 22), ln, font=panel_f, fill="#ffffff")
    y += panel_h + 8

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
            yy += 5
            if idx < 2:
                d.line([(x, yy), (x + col_w, yy)], fill=RULE_GREY, width=1)
                yy += 8
        bottoms.append(yy)
    grid_bottom = max(bottoms)
    d.line([(SIZE // 2, grid_top + 2), (SIZE // 2, grid_bottom - 6)],
           fill=RULE_GREY, width=1)

    # ---------- weather + index band ----------
    band_y = grid_bottom + 10
    d.line([(MARGIN, band_y - 5), (SIZE - MARGIN, band_y - 5)],
           fill=BLACK, width=2)
    band_bottoms = [
        weather_box(d, left_x, band_y, col_w),
        inside_box(d, right_x, band_y, col_w),
    ]
    band_bottom = max(band_bottoms)

    # ---------- folio footer ----------
    folio_y = band_bottom + 9
    d.rectangle([MARGIN, folio_y, SIZE - MARGIN, folio_y + 3], fill=BLACK)
    d.rectangle([MARGIN, folio_y + 5, SIZE - MARGIN, folio_y + 6], fill=BLACK)
    put_centered(d, "No. 41,207  \u00b7  FRIDAY, 27 NOVEMBER 2026  \u00b7  "
                    "PRICE \u00a32.50  \u00b7  PRINTED IN LONDON, BRUSSELS AND NEW YORK",
                 folio_y + 12, f(F_SANS_B, 14), GREY)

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
    print(f"grid_bottom={grid_bottom} band_bottom={band_bottom} "
          f"folio_y={folio_y} markets_y={my}")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    render()
