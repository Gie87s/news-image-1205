#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

# Canvas dimensions
WIDTH = 1024
HEIGHT = 1024

# Colors
COLOR_BG = "#F9F6EE"        # Cream newspaper background
COLOR_INK = "#1A1A1A"       # Dark ink black
COLOR_RED = "#990000"       # Ink-red masthead accent
COLOR_MUTED = "#555555"     # Muted grey for borders and details
COLOR_CARD_BG = "#FFFFFF"   # White card background
COLOR_CHIP_BG = "#2C3E50"   # Default chip background

STORIES = [
    {
        "region": "AMERICAS",
        "chip_color": "#1B365D", # Deep Navy
        "headline": "Senate Interrogates Nvidia Chief Over Export Leakages",
        "detail": "Lawmakers probed advanced semiconductor shipments to foreign markets while executive leadership defended high-performance hardware as vital geopolitical leverage.",
        "icon": "chip"
    },
    {
        "region": "MIDDLE EAST",
        "chip_color": "#8B4513", # Saddle Brown / Bronze
        "headline": "Tehran Sets Maritime Terms as Regional Tensions Surge",
        "detail": "Authorities outlined strict navigational prerequisites following waterway incidents, prompting discussions on potential military responses.",
        "icon": "mine"
    },
    {
        "region": "EUROPE",
        "chip_color": "#2E5A88", # Slate Blue
        "headline": "London and Paris Condemn Fabricated Diplomatic Leak",
        "detail": "Western officials denounced a fraudulent dialogue transcript aimed at distorting joint policies regarding ongoing Eastern European hostilities.",
        "icon": "document"
    },
    {
        "region": "ASIA",
        "chip_color": "#A93226", # Crimson
        "headline": "Dozens Fatally Injured in Papuan Autonomy Clashes",
        "detail": "Law enforcement reported multiple casualties following violent demonstrations centered on regional sovereignty demands.",
        "icon": "flag"
    },
    {
        "region": "FINANCE",
        "chip_color": "#145A32", # Forest Green
        "headline": "Lagarde Transitioning from Central Bank to Davos Leadership",
        "detail": "Outgoing European monetary authority chief received unanimous backing to assume executive direction of the premier international economic forum.",
        "icon": "globe"
    },
    {
        "region": "ASIA",
        "chip_color": "#7D3C98", # Deep Purple
        "headline": "Orbital Kinetic Test Marks Unprecedented Space Capability",
        "detail": "Intelligence reports indicated Beijing attempted an orbital intercept against a terrestrial launch vehicle in a groundbreaking test.",
        "icon": "satellite"
    }
]

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
FONT_TITLE = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
FONT_SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
FONT_SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
FONT_SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
FONT_SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

def wrap_text(text, font, max_width):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        if font.getlength(test_line) <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines

def draw_icon(draw, icon_type, x, y, size=32):
    cx = x + size // 2
    cy = y + size // 2
    color = "#333333"
    accent = "#990000"

    if icon_type == "chip":
        # Microchip: square with pins
        draw.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], outline=color, width=2, fill="#FFFFFF")
        draw.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=accent)
        # Pins left/right/top/bottom
        for i in range(-6, 7, 6):
            draw.line([cx - 14, cy + i, cx - 10, cy + i], fill=color, width=2)
            draw.line([cx + 10, cy + i, cx + 14, cy + i], fill=color, width=2)
            draw.line([cx + i, cy - 14, cx + i, cy - 10], fill=color, width=2)
            draw.line([cx + i, cy + 10, cx + i, cy + 14], fill=color, width=2)

    elif icon_type == "mine":
        # Naval mine: circle with spikes
        r = 9
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2, fill=accent)
        # Spikes
        for angle_deg in [0, 45, 90, 135, 180, 225, 270, 315]:
            import math
            rad = math.radians(angle_deg)
            x1 = cx + int(r * math.cos(rad))
            y1 = cy + int(r * math.sin(rad))
            x2 = cx + int((r + 5) * math.cos(rad))
            y2 = cy + int((r + 5) * math.sin(rad))
            draw.line([x1, y1, x2, y2], fill=color, width=2)

    elif icon_type == "document":
        # Document with lines and seal
        w, h = 22, 28
        dx, dy = cx - w // 2, cy - h // 2
        draw.rectangle([dx, dy, dx + w, dy + h], outline=color, width=2, fill="#FFFFFF")
        # Folded corner
        draw.polygon([(dx + w - 7, dy), (dx + w, dy + 7), (dx + w - 7, dy + 7)], fill=COLOR_MUTED)
        # Text lines
        for i in range(4):
            ly = dy + 8 + i * 5
            draw.line([dx + 4, ly, dx + w - 6, ly], fill=color, width=1)

    elif icon_type == "flag":
        # Protest flag on pole
        draw.line([cx - 8, cy - 14, cx - 8, cy + 14], fill=color, width=2)
        draw.polygon([(cx - 8, cy - 12), (cx + 12, cy - 7), (cx - 8, cy - 2)], fill=accent)
        draw.ellipse([cx - 10, cy - 15, cx - 6, cy - 11], fill=color)

    elif icon_type == "globe":
        # Globe with meridian/parallel
        r = 12
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2, fill="#FFFFFF")
        draw.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=color, width=1)
        draw.line([cx, cy - r, cx, cy + r], fill=color, width=1)
        draw.line([cx - r, cy, cx + r, cy], fill=color, width=1)

    elif icon_type == "satellite":
        # Satellite body and solar panels
        draw.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], outline=color, width=2, fill=accent)
        draw.rectangle([cx - 15, cy - 3, cx - 5, cy + 3], outline=color, width=1, fill="#D0D3D4")
        draw.rectangle([cx + 5, cy - 3, cx + 15, cy + 3], outline=color, width=1, fill="#D0D3D4")
        draw.line([cx, cy + 4, cx, cy + 12], fill=color, width=2)

def generate_image(output_path="entry.png"):
    img = Image.new("RGB", (WIDTH, HEIGHT), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Fonts
    font_masthead = ImageFont.truetype(FONT_TITLE, 46)
    font_sub = ImageFont.truetype(FONT_SERIF, 12)
    font_chip = ImageFont.truetype(FONT_SANS_BOLD, 10)
    font_headline = ImageFont.truetype(FONT_SERIF_BOLD, 15)
    font_detail = ImageFont.truetype(FONT_SERIF, 12)
    font_footer = ImageFont.truetype(FONT_SERIF, 11)

    # 1. Masthead
    title_text = "THE DAILY CHRONICLE"
    title_bbox = font_masthead.getbbox(title_text)
    title_w = title_bbox[2] - title_bbox[0]
    title_x = (WIDTH - title_w) // 2
    title_y = 22
    draw.text((title_x, title_y), title_text, fill=COLOR_RED, font=font_masthead)

    sub_text = "Saturday, 5 December 2026  ·  Global Edition  ·  Vol. CXXIV No. 342"
    sub_bbox = font_sub.getbbox(sub_text)
    sub_w = sub_bbox[2] - sub_bbox[0]
    sub_x = (WIDTH - sub_w) // 2
    sub_y = 78
    draw.text((sub_x, sub_y), sub_text, fill=COLOR_INK, font=font_sub)

    # Double rule under masthead
    rule_y1 = 100
    rule_y2 = 104
    draw.line([36, rule_y1, WIDTH - 36, rule_y1], fill=COLOR_INK, width=2)
    draw.line([36, rule_y2, WIDTH - 36, rule_y2], fill=COLOR_INK, width=1)

    # 2. Grid setup (2 cols x 3 rows)
    margin_left = 36
    margin_top = 120
    content_width = WIDTH - (margin_left * 2) # 1024 - 72 = 952
    col_gap = 20
    col_w = (content_width - col_gap) // 2   # (952 - 20) / 2 = 466

    row_gap = 18
    available_height = 970 - margin_top      # 970 - 120 = 850
    row_h = (available_height - (row_gap * 2)) // 3 # (850 - 36) / 3 = 814 / 3 ≈ 271

    for idx, story in enumerate(STORIES):
        col = idx % 2
        row = idx // 2

        cx = margin_left + col * (col_w + col_gap)
        cy = margin_top + row * (row_h + row_gap)

        # Card background & border
        draw.rectangle([cx, cy, cx + col_w, cy + row_h], fill=COLOR_CARD_BG, outline="#D0CBC5", width=1)
        # Inner accent top border on card
        draw.rectangle([cx, cy, cx + col_w, cy + 4], fill=story["chip_color"])

        pad = 14
        inner_x = cx + pad
        inner_y = cy + pad + 4
        inner_w = col_w - (pad * 2)

        # Region chip (pill/badge)
        chip_text = story["region"]
        chip_bbox = font_chip.getbbox(chip_text)
        chip_tw = chip_bbox[2] - chip_bbox[0]
        chip_th = chip_bbox[3] - chip_bbox[1]
        chip_padx, chip_pady = 8, 4
        chip_w = chip_tw + chip_padx * 2
        chip_h = chip_th + chip_pady * 2

        draw.rounded_rectangle([inner_x, inner_y, inner_x + chip_w, inner_y + chip_h], radius=3, fill=story["chip_color"])
        draw.text((inner_x + chip_padx, inner_y + chip_pady - 1), chip_text, fill="#FFFFFF", font=font_chip)

        # Icon top-right
        icon_size = 32
        icon_x = inner_x + inner_w - icon_size
        icon_y = inner_y
        draw_icon(draw, story["icon"], icon_x, icon_y, size=icon_size)

        # Headline
        headline_y = inner_y + chip_h + 12
        headline_lines = wrap_text(story["headline"], font_headline, inner_w)
        line_height_h = 20
        curr_y = headline_y
        for line in headline_lines:
            draw.text((inner_x, curr_y), line, fill=COLOR_INK, font=font_headline)
            curr_y += line_height_h

        # Separator line between headline and detail
        curr_y += 6
        draw.line([inner_x, curr_y, inner_x + inner_w, inner_y + row_h - 60], fill="#E5E0D8", width=1) # wait, just a short separator line
        # let's do a proper separator line under headline:
        # draw.line([inner_x, curr_y, inner_x + 40, curr_y], fill=story["chip_color"], width=2)
        # curr_y += 10

        # Detail text
        detail_lines = wrap_text(story["detail"], font_detail, inner_w)
        line_height_d = 17
        for line in detail_lines:
            draw.text((inner_x, curr_y), line, fill="#333333", font=font_detail)
            curr_y += line_height_d

    # Footer rule & footer line
    footer_y = 975
    draw.line([margin_left, footer_y, WIDTH - margin_left, footer_y], fill=COLOR_INK, width=1)
    
    footer_text = "© 2026 The Daily Chronicle · All Rights Reserved · Vol. CXXIV · Published Worldwide Daily"
    footer_bbox = font_footer.getbbox(footer_text)
    footer_w = footer_bbox[2] - footer_bbox[0]
    footer_x = (WIDTH - footer_w) // 2
    draw.text((footer_x, footer_y + 8), footer_text, fill=COLOR_MUTED, font=font_footer)

    img.save(output_path, "PNG")
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    generate_image()
