"""
50 Simple WhatsApp Closing Scripts - Premium PDF Bonus Guide
============================================================
Builds a luxury, ready-to-sell PDF bonus with 50 hand-crafted WhatsApp
closing scripts grouped into 10 useful categories.

Brand: Midas Advantage
Site:  https://digitalbundle.midasadvantage.com

Palette:
    Deep Navy       #0B1E3F
    Royal Plum      #2E1A47
    Antique Gold    #D4AF37
    Soft Gold       #E7C76B
    Champagne       #F5E9C8
    Cream Ivory     #FBF7EE
    Light Cream     #FAF1DD   (script card background)
    Charcoal        #1C1C1C
    Muted Gray      #5A5A5A
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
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
CARD_BG   = HexColor("#FAF1DD")
CHARCOAL  = HexColor("#1C1C1C")
MUTED     = HexColor("#5A5A5A")

PAGE_W, PAGE_H = A4   # 595.27 x 841.89 pt

BRAND_NAME = "Created by Midas Advantage"
BRAND_URL  = "https://digitalbundle.midasadvantage.com"

# ---------------------------------------------------------------------------
# 50 Closing Scripts
# Each entry: (category, title, message, when_to_use)
# ---------------------------------------------------------------------------
SCRIPTS = [
    # ---------- 1: Soft & Gentle ----------
    ("Soft & Gentle", "The No-Pressure Close",
     "Hey [Name], no pressure at all - just wanted to check if you're still "
     "considering [product]. Either way is totally fine, just let me know so "
     "I can update my list.",
     "When the buyer feels rushed or hesitant."),

    ("Soft & Gentle", "The Whenever-You're-Ready Close",
     "Hi [Name], I know decisions like this take a moment. Whenever you're "
     "ready, I'm here. The link is still active for you whenever you want "
     "to grab it.",
     "When the buyer is mulling things over privately."),

    ("Soft & Gentle", "The Just-Checking-In Close",
     "Hi [Name], just popping in to see if you had any final questions before "
     "you decide. Happy to help either way.",
     "When the buyer has gone quiet after a good chat."),

    ("Soft & Gentle", "The Open-Door Close",
     "Hi [Name], I'll leave the door open for you. If [product] still feels "
     "right, just send me a YES and I'll send the payment link straight away.",
     "When the buyer is interested but holding back."),

    ("Soft & Gentle", "The Take-Your-Time Close",
     "Hey [Name], take all the time you need. I just wanted to remind you "
     "that I'm a message away if you have any questions.",
     "When the buyer is worried about being pushed."),

    # ---------- 2: Urgency & Scarcity ----------
    ("Urgency & Scarcity", "The Last-Few-Hours Close",
     "Hi [Name], quick heads-up - the [discount/bonus] expires in a few "
     "hours. If you've been thinking about it, this is the moment. Want me "
     "to send the link?",
     "When you have a real expiring offer and need to nudge."),

    ("Urgency & Scarcity", "The Limited-Spots Close",
     "Hi [Name], we're down to [X] spots left and I didn't want you to miss "
     "it. Should I save one for you?",
     "When stock or seats are genuinely limited."),

    ("Urgency & Scarcity", "The Price-Goes-Up Close",
     "Quick reminder [Name] - the price goes up tonight at midnight. If you "
     "want it at the current rate, today is the day. Should I send the link?",
     "When the price is about to increase."),

    ("Urgency & Scarcity", "The Closing-Cart Close",
     "Hi [Name], the cart closes in 2 hours and I don't want you to miss "
     "out. Are you in?",
     "When your launch cart is closing."),

    ("Urgency & Scarcity", "The Bonus-Disappears Close",
     "Hi [Name], just a friendly reminder - the free bonus only goes to "
     "people who order before [time]. Want me to lock yours in?",
     "When a free bonus is tied to a deadline."),

    # ---------- 3: Objection Handler ----------
    ("Objection Handler", "The Price-Concern Close",
     "I totally understand [Name]. Let me ask - if the price wasn't a "
     "factor, would [product] be the right fit for you? If yes, let's see "
     "if we can make it work with our payment plan.",
     "When the buyer says it's too expensive."),

    ("Objection Handler", "The Not-The-Right-Time Close",
     "I hear you [Name]. Quick question though - what would make NOW the "
     "right time? Sometimes the right time never comes unless we create it.",
     "When the buyer says \"not right now\"."),

    ("Objection Handler", "The Need-To-Think Close",
     "Of course [Name], take your time. Out of curiosity, what specifically "
     "do you need to think about? I might be able to help clarify.",
     "When the buyer says \"I need to think\"."),

    ("Objection Handler", "The Talk-To-Partner Close",
     "Totally understand [Name]. Would it help if I sent you a quick summary "
     "you can share with them? Most of my clients say it makes the "
     "conversation easier.",
     "When the buyer needs to consult a partner."),

    ("Objection Handler", "The Will-It-Work-For-Me Close",
     "Great question [Name]. Honestly, [product] works best for people who "
     "[criteria]. From what you've told me, that sounds exactly like you. "
     "Want to give it a try?",
     "When the buyer questions if it's a fit for them."),

    # ---------- 4: Follow-Up ----------
    ("Follow-Up", "The Day-After Close",
     "Hi [Name], just following up on our chat yesterday. Did you get a "
     "chance to think about [product]? Any questions I can answer?",
     "When following up the day after a conversation."),

    ("Follow-Up", "The Three-Day Close",
     "Hi [Name], it's been a few days since we spoke and I wanted to check "
     "in. Are you still interested in [product]?",
     "After a few days of silence."),

    ("Follow-Up", "The Last-Touch Close",
     "Hi [Name], this will be my last message about [product] - I don't "
     "want to be the pushy one. If you ever want to revisit it, I'm here. "
     "Wishing you the best either way.",
     "When you want to step back gracefully."),

    ("Follow-Up", "The Status-Check Close",
     "Hey [Name], where are you at with [product]? A simple YES, NO, or "
     "MAYBE works for me - I just want to know how to support you.",
     "When you need a quick status update."),

    ("Follow-Up", "The Round-Two Close",
     "Hi [Name], I know you said you'd think about it. Just wanted to "
     "check - did you arrive at any decision yet?",
     "When the buyer promised to get back to you."),

    # ---------- 5: Social Proof ----------
    ("Social Proof", "The Recent-Customer Close",
     "Hi [Name], just got off a chat with one of my clients who joined "
     "last week and she's already seeing results. I had a feeling you'd "
     "love this too. Should I get you started?",
     "When you have a fresh customer success story."),

    ("Social Proof", "The Testimonial-Drop Close",
     "Hi [Name], here's what one of my clients just told me: \"This was "
     "hands-down the best decision I made this year.\" Want to be next?",
     "When you have a strong testimonial to share."),

    ("Social Proof", "The X-Customers-Strong Close",
     "Hi [Name], we just hit [X] happy customers this week. You'd be in "
     "great company. Are you ready to join us?",
     "When you've hit a sales milestone."),

    ("Social Proof", "The Similar-To-You Close",
     "Hi [Name], I just helped someone exactly like you and they're loving "
     "the results. I really think this is your move too. Want me to send "
     "the link?",
     "When the buyer matches another happy customer."),

    ("Social Proof", "The Numbers-Don't-Lie Close",
     "Hi [Name], here's a quick stat: most people who try [product] see "
     "[outcome] within [time]. The odds are in your favor. Should I send "
     "the link?",
     "When you have data or stats to share."),

    # ---------- 6: Value Stack ----------
    ("Value Stack", "The Quick-Recap Close",
     "Hi [Name], let me recap what you'd get:  - [Item 1]  - [Item 2]  "
     "- [Item 3].  All for just [price]. Sounds like a solid yes to me. "
     "Should I send the link?",
     "When the buyer needs a clear summary of value."),

    ("Value Stack", "The More-Than-Money Close",
     "Hi [Name], for less than the price of one dinner out, you'll get "
     "[outcome]. Worth it? Should I send the link?",
     "When the price feels high relative to the outcome."),

    ("Value Stack", "The ROI Close",
     "Hi [Name], think about it this way - [product] costs [price], but "
     "the time and money it saves you is worth way more. Ready to make "
     "it yours?",
     "When the buyer wants to justify the cost."),

    ("Value Stack", "The Bundle-Stack Close",
     "Hi [Name], when you order today you also get:  - [Bonus 1]  "
     "- [Bonus 2]  - [Bonus 3].  That's serious extra value. Want me to "
     "send the link?",
     "When you have stackable bonuses to highlight."),

    ("Value Stack", "The Cost-Of-Waiting Close",
     "Hi [Name], every day you wait is another day [pain point] continues. "
     "[Product] takes [short time] to set up. Ready to get started?",
     "When the buyer keeps delaying."),

    # ---------- 7: Decision-Forcing ----------
    ("Decision-Forcing", "The Yes-Or-No Close",
     "Hey [Name], to make this easy: just reply YES if you're in, NO if "
     "it's not for you right now. Either is okay - I just need to know.",
     "When you need a clear decision fast."),

    ("Decision-Forcing", "The Two-Options Close",
     "Hi [Name], two options for you:  1) Pay in full today and lock in "
     "the bonus.  2) Choose the 2-payment plan.  Which works for you?",
     "When the buyer is between two options."),

    ("Decision-Forcing", "The This-Or-That Close",
     "Hi [Name], do you want the Basic Package or the Premium Package? "
     "Let me know and I'll send the link straight away.",
     "When the buyer is choosing between tiers."),

    ("Decision-Forcing", "The Today-Or-Never Close",
     "Hi [Name], I want to be honest - this offer ends today. So it's "
     "either now or it's gone. Are you in?",
     "When today is a true deadline."),

    ("Decision-Forcing", "The Deadline Close",
     "Hi [Name], I need a final answer by [time/date]. Are you ready to "
     "move forward?",
     "When you need to set a firm timeline."),

    # ---------- 8: Recap & Confirmation ----------
    ("Recap & Confirmation", "The Confirm-Details Close",
     "Hi [Name], just to confirm: you'd like the [Package] for [Price], "
     "and you'd like to pay via [method]. Is that correct?",
     "When you're closing the deal and finalising terms."),

    ("Recap & Confirmation", "The Summary-Then-Close Close",
     "So [Name], here's where we are:  - You want [outcome]  - [Product] "
     "is the right fit  - The budget works.  The only thing left is to "
     "send you the link. Ready?",
     "When you're recapping a sales chat into a clear yes."),

    ("Recap & Confirmation", "The What-You-Get Close",
     "To make sure we're aligned [Name], you'll receive: [Deliverable 1], "
     "[Deliverable 2], and [Deliverable 3]. Sounds good? Shall we move "
     "forward?",
     "When you want to clarify deliverables before payment."),

    ("Recap & Confirmation", "The Last-Question Close",
     "Before I send the link [Name], do you have any final questions? "
     "Once we're clear, I'll get you started.",
     "When you want to clear final doubts."),

    ("Recap & Confirmation", "The Locking-It-In Close",
     "Hi [Name], I'm about to lock in your spot. Just confirm with a YES "
     "and I'll send the payment link in the next 5 minutes.",
     "When you're ready to send the payment link."),

    # ---------- 9: Last-Chance ----------
    ("Last-Chance", "The Gentle-Reminder Close",
     "Hi [Name], just a final reminder - [offer] ends in [time]. I'd hate "
     "for you to miss it. Want me to send the link?",
     "When the offer is genuinely about to end."),

    ("Last-Chance", "The Hate-Goodbyes Close",
     "Hi [Name], I never love sending these last-call messages, but I "
     "know you were excited about [product]. Final chance to grab it - "
     "in or out?",
     "When you're sending your final outreach."),

    ("Last-Chance", "The Door-Closing Close",
     "Hi [Name], in [X] minutes the offer disappears for good. I just "
     "wanted to give you one last chance. Should I save you a spot?",
     "When the deadline is hours away."),

    ("Last-Chance", "The One-Word-Reply Close",
     "Hi [Name], one-word answer: are you in? YES or NO? Cart closes soon.",
     "When you want a quick yes or no - no fluff."),

    ("Last-Chance", "The Future-You Close",
     "Hi [Name], imagine yourself one month from now having [outcome]. "
     "That version of you is one decision away. Ready to make it?",
     "When you want to inspire imagination."),

    # ---------- 10: Personal & Friendly ----------
    ("Personal & Friendly", "The Real-Talk Close",
     "Hey [Name], real talk - I've been waiting to see if [product] would "
     "be right for you, and based on what you've shared, I genuinely "
     "think it is. Want to give it a shot?",
     "When you want to be transparent and warm."),

    ("Personal & Friendly", "The Like-Family Close",
     "Hi [Name], I'd tell you exactly what I'd tell my closest friend: "
     "[product] is a no-brainer for someone in your position. What do "
     "you think?",
     "When the relationship is warm and friendly."),

    ("Personal & Friendly", "The Cheering-You-On Close",
     "Hi [Name], whatever you decide, I'm cheering you on. But if you "
     "want me in your corner with [product], just say the word.",
     "When the buyer needs encouragement, not pressure."),

    ("Personal & Friendly", "The I-Believe-In-You Close",
     "Hi [Name], I believe in what you're building. [Product] is going "
     "to make it 10x easier. Ready to make it official?",
     "When you want to validate the buyer's vision."),

    ("Personal & Friendly", "The Let's-Do-This Close",
     "Hi [Name], life is short and your dream is calling. Let's do this. "
     "Reply YES and I'll get you set up in the next 5 minutes.",
     "When you want a confident, upbeat finale."),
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
    c.setStrokeColor(color)
    c.setLineWidth(weight)
    c.line(inset, inset, inset + size, inset)
    c.line(inset, inset, inset, inset + size)
    c.line(PAGE_W - inset, inset, PAGE_W - inset - size, inset)
    c.line(PAGE_W - inset, inset, PAGE_W - inset, inset + size)
    c.line(inset, PAGE_H - inset, inset + size, PAGE_H - inset)
    c.line(inset, PAGE_H - inset, inset, PAGE_H - inset - size)
    c.line(PAGE_W - inset, PAGE_H - inset, PAGE_W - inset - size, PAGE_H - inset)
    c.line(PAGE_W - inset, PAGE_H - inset, PAGE_W - inset, PAGE_H - inset - size)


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


def draw_branded_footer(c, dark_bg=False):
    """'Created by Midas Advantage' + URL at the bottom of each page."""
    text_color = GOLD_SOFT if dark_bg else MUTED
    url_color  = GOLD
    centered_text(c, BRAND_NAME, 38, "Helvetica-Bold", 9, text_color)
    centered_text(c, BRAND_URL, 24, "Helvetica", 8, url_color)
    c.linkURL(BRAND_URL,
              (PAGE_W / 2 - 130, 20, PAGE_W / 2 + 130, 34),
              relative=0, thickness=0)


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

    # Eyebrow
    centered_text(c, "PREMIUM BONUS GUIDE", PAGE_H - 170,
                  "Helvetica-Bold", 14, GOLD)
    c.setFillColor(GOLD)
    c.circle(PAGE_W / 2, PAGE_H - 195, 2.4, stroke=0, fill=1)

    # Big numeral
    centered_text(c, "50", PAGE_H - 300,
                  "Helvetica-Bold", 130, GOLD)

    # Main title
    centered_text(c, "SIMPLE WHATSAPP", PAGE_H - 365,
                  "Helvetica-Bold", 32, CHAMPAGNE)
    centered_text(c, "CLOSING SCRIPTS", PAGE_H - 410,
                  "Helvetica-Bold", 32, CHAMPAGNE)

    double_gold_rule(c, PAGE_H - 450, x1=140, x2=PAGE_W - 140)

    centered_text(c, "Copy. Personalise. Send. Close.",
                  PAGE_H - 488, "Helvetica-Oblique", 20, GOLD_SOFT)

    centered_text(c,
                  "10 Categories  |  50 Ready-to-Use Scripts  |  Boost Your Sales",
                  PAGE_H - 532, "Helvetica", 12, CHAMPAGNE)

    # Bottom badge
    c.setFillColor(GOLD)
    c.roundRect(PAGE_W / 2 - 130, 130, 260, 46, 23, stroke=0, fill=1)
    centered_text(c, "EXCLUSIVE  -  PREMIUM", 158,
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

    centered_text(c, "WELCOME", PAGE_H - 110,
                  "Helvetica-Bold", 14, GOLD)
    double_gold_rule(c, PAGE_H - 130, x1=PAGE_W/2 - 60, x2=PAGE_W/2 + 60)

    centered_text(c, "Words That Close Deals",
                  PAGE_H - 190, "Helvetica-Bold", 32, NAVY)

    body1 = (
        "WhatsApp is where modern business is done - quick, personal, and "
        "powerful. But the difference between a chat that ends in silence "
        "and one that ends in a sale is almost always the closing message."
    )
    body2 = (
        "Inside this guide are 50 hand-crafted closing scripts you can copy, "
        "personalise, and send today. Each one is grouped by purpose so you "
        "can grab the right script for the right moment."
    )
    body3 = (
        "Use them as templates, not as scripts to read word for word. Mix "
        "them with your own voice, swap the placeholders, and watch how "
        "much smoother your conversations close."
    )

    y = PAGE_H - 260
    y = wrapped_text(c, body1, 70, y, PAGE_W - 140,
                     "Helvetica", 16, CHARCOAL, leading=24)
    y -= 14
    y = wrapped_text(c, body2, 70, y, PAGE_W - 140,
                     "Helvetica", 16, CHARCOAL, leading=24)
    y -= 14
    y = wrapped_text(c, body3, 70, y, PAGE_W - 140,
                     "Helvetica", 16, CHARCOAL, leading=24)

    # Quote box
    y -= 30
    c.setFillColor(NAVY)
    c.rect(70, y - 90, PAGE_W - 140, 90, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.2)
    c.rect(70, y - 90, PAGE_W - 140, 90, stroke=1, fill=0)
    centered_text(c, "\"The right words at the right moment",
                  y - 35, "Helvetica-Oblique", 18, CHAMPAGNE)
    centered_text(c, "turn conversations into customers.\"",
                  y - 60, "Helvetica-Oblique", 18, CHAMPAGNE)

    draw_branded_footer(c, dark_bg=False)
    c.showPage()


def page_how_to(c):
    fill_bg(c, IVORY)
    draw_corner_ornaments(c, color=GOLD, inset=36, size=22)

    centered_text(c, "HOW TO USE THIS GUIDE", PAGE_H - 110,
                  "Helvetica-Bold", 14, GOLD)
    double_gold_rule(c, PAGE_H - 130, x1=PAGE_W/2 - 110, x2=PAGE_W/2 + 110)

    centered_text(c, "Four Simple Steps",
                  PAGE_H - 190, "Helvetica-Bold", 32, NAVY)

    steps = [
        ("01", "Pick the Right Moment",
         "Each script has a category and a 'When to use' note. Choose the "
         "one that matches the conversation you're in."),
        ("02", "Personalise the Placeholders",
         "Replace [Name], [product], [price], and other placeholders with "
         "real details. Personalisation always wins."),
        ("03", "Match Your Voice",
         "Read the script out loud. Tweak words so it sounds like YOU. "
         "Authentic always beats robotic."),
        ("04", "Send With Confidence",
         "Hit send, then trust the process. Confident messages close - "
         "needy ones don't."),
    ]

    y = PAGE_H - 260
    for num, title, desc in steps:
        c.setFillColor(NAVY)
        c.circle(95, y - 18, 26, stroke=0, fill=1)
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.2)
        c.circle(95, y - 18, 26, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(GOLD)
        c.drawCentredString(95, y - 24, num)

        c.setFont("Helvetica-Bold", 17)
        c.setFillColor(NAVY)
        c.drawString(140, y - 8, title)

        wrapped_text(c, desc, 140, y - 30, PAGE_W - 210,
                     "Helvetica", 12, CHARCOAL, leading=17)

        y -= 110

    draw_branded_footer(c, dark_bg=False)
    c.showPage()


def page_section_divider(c):
    """Big divider before the 50 scripts begin."""
    fill_bg(c, NAVY)

    c.setFillColor(PLUM)
    c.rect(50, 50, PAGE_W - 100, PAGE_H - 100, stroke=0, fill=1)

    c.setStrokeColor(GOLD)
    c.setLineWidth(1.5)
    c.rect(64, 64, PAGE_W - 128, PAGE_H - 128, stroke=1, fill=0)
    c.setLineWidth(0.5)
    c.rect(72, 72, PAGE_W - 144, PAGE_H - 144, stroke=1, fill=0)

    centered_text(c, "THE COLLECTION", PAGE_H / 2 + 90,
                  "Helvetica-Bold", 18, GOLD)
    double_gold_rule(c, PAGE_H / 2 + 70,
                     x1=PAGE_W/2 - 80, x2=PAGE_W/2 + 80)

    centered_text(c, "50 Closing", PAGE_H / 2 + 20,
                  "Helvetica-Bold", 56, CHAMPAGNE)
    centered_text(c, "Scripts", PAGE_H / 2 - 36,
                  "Helvetica-Bold", 56, GOLD)

    centered_text(c, "Across 10 Powerful Categories",
                  PAGE_H / 2 - 90, "Helvetica-Oblique", 16, CHAMPAGNE)

    # Categories list
    cats = [
        "Soft & Gentle", "Urgency & Scarcity", "Objection Handler",
        "Follow-Up", "Social Proof", "Value Stack",
        "Decision-Forcing", "Recap & Confirmation",
        "Last-Chance", "Personal & Friendly",
    ]
    y = PAGE_H / 2 - 140
    c.setFont("Helvetica", 11)
    c.setFillColor(GOLD_SOFT)
    for i, name in enumerate(cats):
        col = i % 2
        row = i // 2
        x = PAGE_W / 2 + (-110 if col == 0 else 10)
        c.drawString(x, y - row * 22, "- " + name)

    draw_branded_footer(c, dark_bg=True)
    c.showPage()


def draw_script_block(c, script, index, y_top, area_height):
    """
    Draws a single script block within the vertical band [y_top - area_height, y_top].
    Layout (top to bottom inside the block):
        Category label  ->  big number + title  ->  gold rule
        Message card    ->  When-to-use line
    """
    category, title, message, when = script

    # Category label
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(GOLD)
    c.drawString(70, y_top - 14, category.upper())

    # Big number on left
    num_str = f"{index:02d}"
    c.setFont("Helvetica-Bold", 60)
    c.setFillColor(GOLD)
    c.drawString(60, y_top - 78, num_str)

    # Title to the right of the number
    title_x = 150
    c.setFont("Helvetica-Bold", 21)
    c.setFillColor(NAVY)
    title_lines = simpleSplit(title, "Helvetica-Bold", 21, PAGE_W - title_x - 70)
    ty = y_top - 50
    for line in title_lines:
        c.drawString(title_x, ty, line)
        ty -= 24

    # Gold rule under the title block
    rule_y = y_top - 95
    gold_rule(c, rule_y, x1=70, x2=180, weight=2)

    # Message card
    card_top   = rule_y - 14
    card_bottom = y_top - area_height + 50  # leave room for when-to-use
    card_h = card_top - card_bottom
    card_x = 60
    card_w = PAGE_W - 120

    c.setFillColor(CARD_BG)
    c.roundRect(card_x, card_bottom, card_w, card_h, 10, stroke=0, fill=1)

    # Gold left accent bar
    c.setFillColor(GOLD)
    c.rect(card_x, card_bottom, 5, card_h, stroke=0, fill=1)

    # Light gold border
    c.setStrokeColor(GOLD_SOFT)
    c.setLineWidth(0.6)
    c.roundRect(card_x, card_bottom, card_w, card_h, 10, stroke=1, fill=0)

    # Message text
    msg_x = card_x + 22
    msg_y = card_top - 22
    msg_max_w = card_w - 44
    wrapped_text(c, message, msg_x, msg_y, msg_max_w,
                 "Helvetica", 13, CHARCOAL, leading=19)

    # When-to-use line below the card
    when_y = card_bottom - 18
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(GOLD)
    c.drawString(70, when_y, "WHEN TO USE")
    c.setFont("Helvetica-Oblique", 11)
    c.setFillColor(MUTED)
    c.drawString(155, when_y, when)


def page_scripts_pair(c, index1, total, scripts):
    """Render one page containing 2 scripts (index1 and index1+1, if exists)."""
    fill_bg(c, IVORY)

    # Top branded band
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - 80, PAGE_W, 80, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.rect(0, PAGE_H - 86, PAGE_W, 6, stroke=0, fill=1)

    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(GOLD)
    c.drawString(70, PAGE_H - 45, "THE WHATSAPP VAULT")
    c.setFont("Helvetica", 11)
    c.setFillColor(CHAMPAGNE)
    c.drawRightString(PAGE_W - 70, PAGE_H - 45,
                      f"Script {index1} - {min(index1+1, total)} of {total}")
    c.setFont("Helvetica-Oblique", 10)
    c.setFillColor(GOLD_SOFT)
    c.drawString(70, PAGE_H - 65, "Premium Bonus Guide")

    # Top script block (y=420 to ~y=PAGE_H-90)
    top_y_top = PAGE_H - 100         # 742
    top_height = 320                  # block height
    draw_script_block(c, scripts[index1 - 1], index1, top_y_top, top_height)

    # Center decorative divider
    mid_y = PAGE_H - 100 - top_height - 18  # ~404
    c.setFillColor(GOLD)
    c.circle(PAGE_W / 2, mid_y, 3, stroke=0, fill=1)
    gold_rule(c, mid_y, x1=110, x2=PAGE_W / 2 - 18, weight=0.8)
    gold_rule(c, mid_y, x1=PAGE_W / 2 + 18, x2=PAGE_W - 110, weight=0.8)

    # Bottom script (only if exists)
    if index1 + 1 <= total:
        bot_y_top = mid_y - 20        # ~384
        bot_height = 320
        draw_script_block(c, scripts[index1], index1 + 1, bot_y_top, bot_height)

    draw_branded_footer(c, dark_bg=False)
    c.showPage()


def page_pro_tips(c):
    fill_bg(c, IVORY)
    draw_corner_ornaments(c, color=GOLD, inset=36, size=22)

    centered_text(c, "BEST PRACTICES", PAGE_H - 110,
                  "Helvetica-Bold", 14, GOLD)
    double_gold_rule(c, PAGE_H - 130, x1=PAGE_W/2 - 90, x2=PAGE_W/2 + 90)

    centered_text(c, "Pro Tips For Closing Like A Pro",
                  PAGE_H - 190, "Helvetica-Bold", 26, NAVY)

    tips = [
        ("Personalise Every Time",
         "Use the buyer's name, reference past chats, mention their goal."),
        ("One Ask Per Message",
         "Don't bury the call to action. Ask one clear question and wait."),
        ("Keep It Short",
         "WhatsApp is not email. 1-3 short sentences usually wins."),
        ("Mind The Timing",
         "Avoid late nights and very early mornings. Respect their time."),
        ("Mirror Their Tone",
         "Casual buyer? Be casual. Formal buyer? Tighten up."),
        ("Follow Up 3-5 Times",
         "Most sales come on follow-up 3, 4, or 5 - not the first try."),
        ("Confidence Over Desperation",
         "If you sound unsure, they will be too. Lead with calm confidence."),
        ("Always Have A Next Step",
         "End every message with a clear question or action."),
    ]

    y = PAGE_H - 250
    for title, desc in tips:
        c.setFillColor(GOLD)
        c.circle(80, y - 6, 4, stroke=0, fill=1)

        c.setFont("Helvetica-Bold", 14)
        c.setFillColor(NAVY)
        c.drawString(100, y, title)

        c.setFont("Helvetica", 12)
        c.setFillColor(CHARCOAL)
        c.drawString(100, y - 18, desc)

        y -= 50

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
    double_gold_rule(c, PAGE_H - 240, x1=PAGE_W/2 - 80, x2=PAGE_W/2 + 80)

    centered_text(c, "Now Go Close",
                  PAGE_H - 310, "Helvetica-Bold", 38, CHAMPAGNE)
    centered_text(c, "More Deals.",
                  PAGE_H - 360, "Helvetica-Bold", 38, GOLD)

    centered_text(c, "You now have 50 ready-to-use scripts",
                  PAGE_H - 420, "Helvetica-Oblique", 16, CHAMPAGNE)
    centered_text(c, "for every kind of WhatsApp conversation.",
                  PAGE_H - 445, "Helvetica-Oblique", 16, CHAMPAGNE)
    centered_text(c, "Pick one. Personalise it. Send it. Win.",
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

    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(NAVY)
    c.drawCentredString(cx, cy + 15, "PREMIUM")
    c.setFont("Helvetica-Bold", 22)
    c.drawCentredString(cx, cy - 7, "50")
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(cx, cy - 22, "SCRIPTS")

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
def build(out_path="50_WhatsApp_Closing_Scripts_Premium_Guide.pdf"):
    c = canvas.Canvas(out_path, pagesize=A4)
    c.setTitle("50 Simple WhatsApp Closing Scripts - Premium Bonus Guide")
    c.setAuthor("Midas Advantage")
    c.setSubject("50 ready-to-use WhatsApp closing scripts across 10 categories")
    c.setKeywords(["WhatsApp", "Closing Scripts", "Sales", "Bonus", "Premium",
                   "Midas Advantage"])

    page_cover(c)
    page_intro(c)
    page_how_to(c)
    page_section_divider(c)

    total = len(SCRIPTS)
    i = 1
    while i <= total:
        page_scripts_pair(c, i, total, SCRIPTS)
        i += 2

    page_pro_tips(c)
    page_closing(c)

    c.save()
    print(f"PDF written: {out_path}")


if __name__ == "__main__":
    build()
