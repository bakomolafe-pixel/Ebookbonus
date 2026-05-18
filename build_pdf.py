"""
Premium PDF Bonus Guide Generator
=================================
Builds a luxurious, high-impact PDF guide that delivers 150+ Canva templates
across 9 template packs. Designed as a sellable bonus product.

Palette (luxury / premium feel):
    Deep Navy       #0B1E3F   - background, cover
    Royal Plum      #2E1A47   - secondary accent
    Antique Gold    #D4AF37   - accents, dividers, headings
    Soft Champagne  #F5E9C8   - body text on dark / accent
    Cream Ivory     #FBF7EE   - light page background
    Charcoal        #1C1C1C   - body text on light pages
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

# ---------------------------------------------------------------------------
# Colors
# ---------------------------------------------------------------------------
NAVY      = HexColor("#0B1E3F")
PLUM      = HexColor("#2E1A47")
GOLD      = HexColor("#D4AF37")
GOLD_SOFT = HexColor("#E7C76B")
CHAMPAGNE = HexColor("#F5E9C8")
IVORY     = HexColor("#FBF7EE")
CHARCOAL  = HexColor("#1C1C1C")
MUTED     = HexColor("#5A5A5A")

PAGE_W, PAGE_H = A4   # 595.27 x 841.89 pt

# ---------------------------------------------------------------------------
# Template data
# ---------------------------------------------------------------------------
TEMPLATES = [
    ("Template Pack 01",
     "The Signature Collection",
     "A premium opening set of ready-to-use Canva designs perfect for "
     "social posts, promos, and brand storytelling.",
     "https://www.canva.com/design/DAGvNCz5cis/A1lYf1DxM_NNhuX_aIHOTg/view?utm_content=DAGvNCz5cis&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 02",
     "The Editorial Set",
     "Sleek, magazine-style layouts crafted for creators who want a "
     "high-end, content-first aesthetic.",
     "https://www.canva.com/design/DAGvTsZXyZY/riOQnw_3TT0Ne91APUNZMQ/view?utm_content=DAGvTsZXyZY&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 03",
     "The Boutique Series",
     "Elegant, minimal templates ideal for fashion brands, lifestyle "
     "creators, and luxury small businesses.",
     "https://www.canva.com/design/DAGvV4q7KH0/SdiJGbA_b9qexds5iu0r5w/view?utm_content=DAGvV4q7KH0&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 04",
     "The Creator Studio",
     "Punchy, scroll-stopping designs for content creators, coaches, "
     "and digital product sellers.",
     "https://www.canva.com/design/DAGvaRHj3yg/WLIXdscVYfZdNqMh_1yzzA/view?utm_content=DAGvaRHj3yg&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 05",
     "The Brand Builder",
     "Cohesive identity-first templates designed to give your brand "
     "an instantly recognizable look.",
     "https://www.canva.com/design/DAGvaskloAI/kNYUSixNXiZmq4InmLaUZQ/view?utm_content=DAGvaskloAI&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 06",
     "The Modern Marketer",
     "Bold, conversion-driven layouts perfect for offers, launches, "
     "and email-style promotions.",
     "https://www.canva.com/design/DAGvb0iIGac/GJal7nZus2cxqiVn_x9Phg/view?utm_content=DAGvb0iIGac&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 07",
     "The Storyteller",
     "Beautifully balanced narrative templates for carousels, mini "
     "lessons, and educational content.",
     "https://www.canva.com/design/DAGvY-2gjdU/1WhLRW_2uUHenyXbQAm2JQ/view?utm_content=DAGvY-2gjdU&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 08",
     "The Luxe Edit",
     "Refined, high-contrast designs with a luxury editorial feel for "
     "premium offers and standout posts.",
     "https://www.canva.com/design/DAGvaHl5_uk/dk9FnEbVvNtBfLjoURjskw/view?utm_content=DAGvaHl5_uk&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),

    ("Template Pack 09",
     "The Power Finale",
     "A versatile finale set blending bold typography and clean visuals "
     "to round out your full template arsenal.",
     "https://www.canva.com/design/DAGhoHcBgSU/DI8EffumpIhBQy_NJaa0Lw/view?utm_content=DAGhoHcBgSU&utm_campaign=designshare&utm_medium=link&utm_source=publishsharelink&mode=preview"),
]

# ---------------------------------------------------------------------------
# Drawing helpers
# ---------------------------------------------------------------------------
def fill_bg(c, color):
    c.setFillColor(color)
    c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)


def gold_rule(c, y, x1=70, x2=PAGE_W - 70, weight=1.2):
    c.setStrokeColor(GOLD)
    c.setLineWidth(weight)
    c.line(x1, y, x2, y)


def double_gold_rule(c, y, x1=70, x2=PAGE_W - 70):
    gold_rule(c, y, x1, x2, weight=1.5)
    gold_rule(c, y - 5, x1, x2, weight=0.6)


def draw_corner_ornaments(c, color=GOLD, inset=36, size=22, weight=1.2):
    """Subtle gold corner brackets — premium book feel."""
    c.setStrokeColor(color)
    c.setLineWidth(weight)
    # bottom-left
    c.line(inset, inset, inset + size, inset)
    c.line(inset, inset, inset, inset + size)
    # bottom-right
    c.line(PAGE_W - inset, inset, PAGE_W - inset - size, inset)
    c.line(PAGE_W - inset, inset, PAGE_W - inset, inset + size)
    # top-left
    c.line(inset, PAGE_H - inset, inset + size, PAGE_H - inset)
    c.line(inset, PAGE_H - inset, inset, PAGE_H - inset - size)
    # top-right
    c.line(PAGE_W - inset, PAGE_H - inset, PAGE_W - inset - size, PAGE_H - inset)
    c.line(PAGE_W - inset, PAGE_H - inset, PAGE_W - inset, PAGE_H - inset - size)


BRAND_NAME = "Created by Midas Advantage"
BRAND_URL  = "https://digitalbundle.midasadvantage.com"


def draw_branded_footer(c, dark_bg=False):
    """Adds 'Created by Midas Advantage' + website URL at the bottom of every page."""
    text_color = GOLD_SOFT if dark_bg else MUTED
    url_color  = GOLD if dark_bg else GOLD
    y_name = 38
    y_url  = 24
    centered_text(c, BRAND_NAME, y_name, "Helvetica-Bold", 9, text_color)
    centered_text(c, BRAND_URL, y_url, "Helvetica", 8, url_color)
    # Make the URL clickable
    c.linkURL(BRAND_URL,
              (PAGE_W / 2 - 130, y_url - 4, PAGE_W / 2 + 130, y_url + 10),
              relative=0, thickness=0)


def centered_text(c, text, y, font, size, color):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(PAGE_W / 2, y, text)


def wrapped_text(c, text, x, y, max_w, font, size, color, leading=None):
    if leading is None:
        leading = size * 1.45
    c.setFont(font, size)
    c.setFillColor(color)
    lines = simpleSplit(text, font, size, max_w)
    for line in lines:
        c.drawString(x, y, line)
        y -= leading
    return y


# ---------------------------------------------------------------------------
# Page builders
# ---------------------------------------------------------------------------
def page_cover(c):
    fill_bg(c, NAVY)

    # Layered plum panel
    c.setFillColor(PLUM)
    c.rect(40, 40, PAGE_W - 80, PAGE_H - 80, stroke=0, fill=1)

    # Gold double border
    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(56, 56, PAGE_W - 112, PAGE_H - 112, stroke=1, fill=0)
    c.setLineWidth(0.6)
    c.rect(64, 64, PAGE_W - 128, PAGE_H - 128, stroke=1, fill=0)

    draw_corner_ornaments(c, color=GOLD, inset=80, size=28, weight=1.4)

    # Eyebrow tag
    centered_text(c, "PREMIUM BONUS GUIDE", PAGE_H - 170,
                  "Helvetica-Bold", 14, GOLD)

    # Decorative dot
    c.setFillColor(GOLD)
    c.circle(PAGE_W / 2, PAGE_H - 195, 2.4, stroke=0, fill=1)

    # Main title — huge
    centered_text(c, "150+", PAGE_H - 290,
                  "Helvetica-Bold", 120, GOLD)
    centered_text(c, "READY-TO-USE", PAGE_H - 360,
                  "Helvetica-Bold", 38, CHAMPAGNE)
    centered_text(c, "CANVA TEMPLATES", PAGE_H - 410,
                  "Helvetica-Bold", 38, CHAMPAGNE)

    # Subtitle
    double_gold_rule(c, PAGE_H - 450, x1=140, x2=PAGE_W - 140)

    centered_text(c, "The Ultimate Creator's Vault",
                  PAGE_H - 490, "Helvetica-Oblique", 22, GOLD_SOFT)

    centered_text(c, "9 Curated Template Packs  |  Instant Access  |  Fully Editable",
                  PAGE_H - 540, "Helvetica", 13, CHAMPAGNE)

    # Bottom badge
    c.setFillColor(GOLD)
    c.roundRect(PAGE_W / 2 - 120, 130, 240, 46, 23, stroke=0, fill=1)
    centered_text(c, "EXCLUSIVE  •  PREMIUM", 158,
                  "Helvetica-Bold", 14, NAVY)

    # Branding on cover
    centered_text(c, BRAND_NAME, 100, "Helvetica-Bold", 12, CHAMPAGNE)
    centered_text(c, BRAND_URL, 82, "Helvetica", 10, GOLD_SOFT)
    c.linkURL(BRAND_URL,
              (PAGE_W / 2 - 140, 78, PAGE_W / 2 + 140, 94),
              relative=0, thickness=0)

    c.showPage()


def page_intro(c):
    fill_bg(c, IVORY)
    draw_corner_ornaments(c, color=GOLD, inset=36, size=22)

    # Top eyebrow
    centered_text(c, "WELCOME", PAGE_H - 110,
                  "Helvetica-Bold", 14, GOLD)
    double_gold_rule(c, PAGE_H - 130, x1=PAGE_W/2 - 60, x2=PAGE_W/2 + 60)

    # Title
    centered_text(c, "A Note Before You Begin",
                  PAGE_H - 190, "Helvetica-Bold", 32, NAVY)

    body = (
        "Inside this guide you will unlock more than one hundred and fifty "
        "premium, ready-to-use Canva templates carefully grouped into nine "
        "stunning packs."
    )
    body2 = (
        "Each pack has been hand-picked to help you create scroll-stopping "
        "content, build a recognisable brand, and launch offers that look "
        "polished and professional - without spending hours designing from "
        "scratch."
    )
    body3 = (
        "Treat this collection like a designer's vault. Open a pack, choose "
        "a layout, edit it inside Canva, and publish. Your brand. Your "
        "voice. Effortlessly elevated."
    )

    y = PAGE_H - 260
    y = wrapped_text(c, body,  70, y, PAGE_W - 140, "Helvetica", 16, CHARCOAL, leading=24)
    y -= 14
    y = wrapped_text(c, body2, 70, y, PAGE_W - 140, "Helvetica", 16, CHARCOAL, leading=24)
    y -= 14
    y = wrapped_text(c, body3, 70, y, PAGE_W - 140, "Helvetica", 16, CHARCOAL, leading=24)

    # Highlight quote
    y -= 30
    c.setFillColor(NAVY)
    c.rect(70, y - 90, PAGE_W - 140, 90, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.2)
    c.rect(70, y - 90, PAGE_W - 140, 90, stroke=1, fill=0)

    centered_text(c, "\"Great design is the fastest way",
                  y - 35, "Helvetica-Oblique", 18, CHAMPAGNE)
    centered_text(c, "to look like a premium brand.\"",
                  y - 60, "Helvetica-Oblique", 18, CHAMPAGNE)

    # Footer
    draw_branded_footer(c, dark_bg=False)

    c.showPage()


def page_how_to(c):
    fill_bg(c, IVORY)
    draw_corner_ornaments(c, color=GOLD, inset=36, size=22)

    centered_text(c, "HOW TO USE THIS GUIDE", PAGE_H - 110,
                  "Helvetica-Bold", 14, GOLD)
    double_gold_rule(c, PAGE_H - 130, x1=PAGE_W/2 - 110, x2=PAGE_W/2 + 110)

    centered_text(c, "Three Simple Steps",
                  PAGE_H - 190, "Helvetica-Bold", 32, NAVY)

    steps = [
        ("01",
         "Tap Any Template Link",
         "Each pack on the following pages contains a clickable link. "
         "Tap it to open the collection inside Canva."),
        ("02",
         "Swipe Right To See All Designs",
         "After opening a pack, swipe to the right to browse every "
         "template inside that pack."),
        ("03",
         "Click Use Template & Edit",
         "Pick the design you love, tap \"Use template\", customise the "
         "text and colours, then download or post directly."),
    ]

    y = PAGE_H - 260
    for num, title, desc in steps:
        # Gold number circle
        c.setFillColor(NAVY)
        c.circle(95, y - 18, 26, stroke=0, fill=1)
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.2)
        c.circle(95, y - 18, 26, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(GOLD)
        c.drawCentredString(95, y - 24, num)

        # Title
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(NAVY)
        c.drawString(140, y - 8, title)

        # Description
        wrapped_text(c, desc, 140, y - 32, PAGE_W - 210,
                     "Helvetica", 13, CHARCOAL, leading=18)

        y -= 130

    # Pro tip box
    c.setFillColor(GOLD)
    c.rect(70, 110, PAGE_W - 140, 80, stroke=0, fill=1)
    centered_text(c, "PRO TIP",
                  165, "Helvetica-Bold", 13, NAVY)
    centered_text(c, "Save your favourite templates to a Canva folder so",
                  142, "Helvetica-Oblique", 13, NAVY)
    centered_text(c, "you can return to them again and again.",
                  124, "Helvetica-Oblique", 13, NAVY)

    draw_branded_footer(c, dark_bg=False)

    c.showPage()


def page_section_title(c):
    """Big divider page before the template list."""
    fill_bg(c, NAVY)

    c.setFillColor(PLUM)
    c.rect(50, 50, PAGE_W - 100, PAGE_H - 100, stroke=0, fill=1)

    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.rect(64, 64, PAGE_W - 128, PAGE_H - 128, stroke=1, fill=0)
    c.setLineWidth(0.5)
    c.rect(72, 72, PAGE_W - 144, PAGE_H - 144, stroke=1, fill=0)

    centered_text(c, "THE COLLECTION", PAGE_H / 2 + 80,
                  "Helvetica-Bold", 18, GOLD)
    double_gold_rule(c, PAGE_H / 2 + 60,
                     x1=PAGE_W/2 - 80, x2=PAGE_W/2 + 80)

    centered_text(c, "9 Premium",
                  PAGE_H / 2 + 10, "Helvetica-Bold", 60, CHAMPAGNE)
    centered_text(c, "Template Packs",
                  PAGE_H / 2 - 50, "Helvetica-Bold", 60, GOLD)

    centered_text(c, "Tap each link. Swipe right. Edit. Publish.",
                  PAGE_H / 2 - 110, "Helvetica-Oblique", 16, CHAMPAGNE)

    draw_branded_footer(c, dark_bg=True)

    c.showPage()


def page_template(c, index, total, pack_label, pack_subtitle, description, url):
    fill_bg(c, IVORY)

    # Top decorative band
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - 90, PAGE_W, 90, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.rect(0, PAGE_H - 96, PAGE_W, 6, stroke=0, fill=1)

    # Top-band content
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(GOLD)
    c.drawString(70, PAGE_H - 50, "THE CANVA VAULT")

    c.setFont("Helvetica", 11)
    c.setFillColor(CHAMPAGNE)
    c.drawRightString(PAGE_W - 70, PAGE_H - 50,
                      f"{index} of {total}")

    c.setFont("Helvetica-Oblique", 10)
    c.setFillColor(GOLD_SOFT)
    c.drawString(70, PAGE_H - 70, "Premium Template Bonus Guide")

    # Big number
    c.setFont("Helvetica-Bold", 150)
    c.setFillColor(GOLD)
    c.drawString(60, PAGE_H - 270, f"{index:02d}")

    # Pack label (small uppercase)
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(NAVY)
    c.drawString(70, PAGE_H - 305, pack_label.upper())

    # Pack subtitle (huge)
    c.setFont("Helvetica-Bold", 36)
    c.setFillColor(NAVY)
    title_lines = simpleSplit(pack_subtitle, "Helvetica-Bold", 36, PAGE_W - 140)
    y = PAGE_H - 345
    for line in title_lines:
        c.drawString(70, y, line)
        y -= 42

    # Gold rule
    gold_rule(c, y - 5, x1=70, x2=200, weight=2)

    # Description
    y = wrapped_text(c, description, 70, y - 40,
                     PAGE_W - 140, "Helvetica", 16, CHARCOAL, leading=24)

    # Access Card
    card_top = 280
    card_h = 150
    card_x = 60
    card_w = PAGE_W - 120

    c.setFillColor(NAVY)
    c.roundRect(card_x, card_top - card_h, card_w, card_h, 14,
                stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.2)
    c.roundRect(card_x, card_top - card_h, card_w, card_h, 14,
                stroke=1, fill=0)

    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(GOLD)
    c.drawString(card_x + 24, card_top - 30, "ACCESS THIS PACK")

    c.setFont("Helvetica-Bold", 22)
    c.setFillColor(CHAMPAGNE)
    c.drawString(card_x + 24, card_top - 60, "Tap the button below")

    c.setFont("Helvetica-Oblique", 12)
    c.setFillColor(GOLD_SOFT)
    c.drawString(card_x + 24, card_top - 80,
                 "Then swipe right to see every template in this pack.")

    # Big gold button
    btn_x = card_x + 24
    btn_y = card_top - 130
    btn_w = card_w - 48
    btn_h = 40
    c.setFillColor(GOLD)
    c.roundRect(btn_x, btn_y, btn_w, btn_h, 20, stroke=0, fill=1)
    c.setFont("Helvetica-Bold", 15)
    c.setFillColor(NAVY)
    c.drawCentredString(btn_x + btn_w / 2, btn_y + 14,
                        "OPEN TEMPLATE PACK ON CANVA  >")

    # Make the entire card and the visible URL clickable
    c.linkURL(url,
              (card_x, card_top - card_h, card_x + card_w, card_top),
              relative=0, thickness=0)

    # Subtle URL line under button
    c.setFont("Helvetica", 8.5)
    c.setFillColor(GOLD_SOFT)
    c.drawCentredString(PAGE_W / 2, 250, "Direct link:")
    c.setFillColor(NAVY)
    short_url = url if len(url) < 110 else url[:107] + "..."
    c.setFont("Helvetica", 8)
    c.drawCentredString(PAGE_W / 2, 238, short_url)
    c.linkURL(url, (60, 230, PAGE_W - 60, 256),
              relative=0, thickness=0)

    # Footer ornament
    draw_corner_ornaments(c, color=GOLD, inset=30, size=18, weight=1)
    centered_text(c, "* * *", 110, "Helvetica-Bold", 14, GOLD)
    centered_text(c, "Curated Premium Bonus  |  Edit Inside Canva",
                  85, "Helvetica-Oblique", 10, MUTED)

    draw_branded_footer(c, dark_bg=False)

    c.showPage()


def page_closing(c):
    fill_bg(c, NAVY)

    c.setFillColor(PLUM)
    c.rect(40, 40, PAGE_W - 80, PAGE_H - 80, stroke=0, fill=1)

    c.setStrokeColor(GOLD)
    c.setLineWidth(2)
    c.rect(56, 56, PAGE_W - 112, PAGE_H - 112, stroke=1, fill=0)
    c.setLineWidth(0.6)
    c.rect(64, 64, PAGE_W - 128, PAGE_H - 128, stroke=1, fill=0)

    draw_corner_ornaments(c, color=GOLD, inset=80, size=26, weight=1.4)

    centered_text(c, "THANK YOU", PAGE_H - 220,
                  "Helvetica-Bold", 18, GOLD)
    double_gold_rule(c, PAGE_H - 240,
                     x1=PAGE_W/2 - 80, x2=PAGE_W/2 + 80)

    centered_text(c, "Now Go Create",
                  PAGE_H - 310, "Helvetica-Bold", 38, CHAMPAGNE)
    centered_text(c, "Something Beautiful.",
                  PAGE_H - 360, "Helvetica-Bold", 38, GOLD)

    centered_text(c, "Your premium template vault is officially yours.",
                  PAGE_H - 420, "Helvetica-Oblique", 16, CHAMPAGNE)
    centered_text(c, "Open a pack, customise it in minutes, and publish",
                  PAGE_H - 445, "Helvetica-Oblique", 16, CHAMPAGNE)
    centered_text(c, "with the polish of a high-end brand.",
                  PAGE_H - 470, "Helvetica-Oblique", 16, CHAMPAGNE)

    # Gold seal
    cx, cy = PAGE_W / 2, 230
    c.setFillColor(GOLD)
    c.circle(cx, cy, 55, stroke=0, fill=1)
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.2)
    c.circle(cx, cy, 55, stroke=1, fill=0)
    c.setStrokeColor(GOLD_SOFT)
    c.setLineWidth(0.6)
    c.circle(cx, cy, 49, stroke=1, fill=0)

    c.setFont("Helvetica-Bold", 11)
    c.setFillColor(NAVY)
    c.drawCentredString(cx, cy + 14, "PREMIUM")
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(cx, cy - 6, "150+")
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(cx, cy - 22, "TEMPLATES")

    centered_text(c, "Crafted as an exclusive bonus for premium customers.",
                  130, "Helvetica-Oblique", 11, GOLD_SOFT)

    # Branding on closing page
    centered_text(c, BRAND_NAME, 100, "Helvetica-Bold", 12, CHAMPAGNE)
    centered_text(c, BRAND_URL, 82, "Helvetica", 10, GOLD_SOFT)
    c.linkURL(BRAND_URL,
              (PAGE_W / 2 - 140, 78, PAGE_W / 2 + 140, 94),
              relative=0, thickness=0)

    c.showPage()


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
def build(out_path="150_Plus_Canva_Templates_Premium_Guide.pdf"):
    c = canvas.Canvas(out_path, pagesize=A4)
    c.setTitle("150+ Ready-To-Use Canva Templates - Premium Bonus Guide")
    c.setAuthor("Midas Advantage")
    c.setSubject("9 Premium Canva Template Packs - Bonus Resource")
    c.setKeywords(["Canva", "Templates", "Bonus", "Premium", "Digital Product"])

    page_cover(c)
    page_intro(c)
    page_how_to(c)
    page_section_title(c)

    total = len(TEMPLATES)
    for i, (label, subtitle, desc, url) in enumerate(TEMPLATES, start=1):
        page_template(c, i, total, label, subtitle, desc, url)

    page_closing(c)

    c.save()
    print(f"PDF written: {out_path}")


if __name__ == "__main__":
    build()
