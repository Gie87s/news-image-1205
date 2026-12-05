#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw, ImageFont

# Canvas dimensions
WIDTH = 1024
HEIGHT = 1024

# Colors - refined vintage newspaper palette
COLOR_BG = "#F7F3E9"        # Warm cream newspaper background
COLOR_INK = "#141414"       # Deep ink black
COLOR_RED = "#8B0000"       # Rich burgundy/ink-red masthead accent
COLOR_MUTED = "#666666"     # Muted grey for borders and details
COLOR_CARD_BG = "#FFFFFF"   # White card background
COLOR_BANNER_BG = "#F2EFE9" # Soft vintage tint for headline banners

STORIES = [
    {
        "region": "AMERICAS",
        "chip_color": "#1B365D", # Deep Navy
        "headline": "Senate Grills Nvidia Chief Over Advanced Export Leakages",
        "detail": "Lawmakers probed high-performance semiconductor shipments while leadership defended cutting-edge hardware as essential geopolitical leverage.",
        "icon": "chip"
    },
    {
        "region": "MIDDLE EAST",
        "chip_color": "#8B4513", # Bronze / Saddle Brown
        "headline": "Tehran Imposes Stricter Straits Navigation Mandates",
        "detail": "Authorities outlined strict waterway preconditions following naval mine incidents, as international capitals debate countermeasures.",
        "icon": "mine"
    },
    {
        "region": "EUROPE",
        "chip_color": "#2E5A88", # Slate Blue
        "headline": "London and Paris Expose Fabricated Alliance Transcript",
        "detail": "Western diplomats denounced a forged dialogue record designed to distort allied consensus regarding Eastern European security.",
        "icon": "document"
    },
    {
        "region": "ASIA",
        "chip_color": "#A93226", # Crimson
        "headline": "Fatal Clashes Erupt Amid Renewed Papuan Unrest",
        "detail": "Security forces confirmed multiple casualties following intense demonstrations centered on regional sovereignty demands.",
        "icon": "flag"
    },
    {
        "region": "FINANCE",
        "chip_color": "#145A32", # Forest Green
        "headline": "Lagarde Unanimously Chosen to Lead World Economic Forum",
        "detail": "The outgoing European Central Bank president prepares to transition into executive command of Davos summit leadership.",
        "icon": "globe"
    },
    {
        "region": "ASIA",
        "chip_color": "#7D3C98", # Deep Purple
        "headline": "Beijing Tests Breakthrough Orbital Intercept Capability",
        "detail": "Intelligence analysts report an unprecedented kinetic test targeting a terrestrial launch vehicle from an orbiting platform.",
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
    color = "#222222"
    accent = "#8B0000"

    if icon_type == "chip":
        draw.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], outline=color, width=2, fill="#FFFFFF")
        draw.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=accent)
        for i in range(-6, 7, 6):
            draw.line([cx - 14, cy + i, cx - 10, cy + i], fill=color, width=2)
            draw.line([cx + 10, cy + i, cx + 14, cy + i], fill=color, width=2)
            draw.line([cx + i, cy - 14, cx + i, cy - 10], fill=color, width=2)
            draw.line([cx + i, cy + 10, cx + i, cy + 14], fill=color, width=2)

    elif icon_type == "mine":
        r = 9
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2, fill=accent)
        for angle_deg in [0, 45, 90, 135, 180, 225, 270, 315]:
            import math
            rad = math.radians(angle_deg)
            x1 = cx + int(r * math.cos(rad))
            y1 = cy + int(r * math.sin(rad))
            x2 = cx + int((r + 5) * math.cos(rad))
            y2 = cy + int((r + 5) * math.sin(rad))
            draw.line([x1, y1, x2, y2], fill=color, width=2)

    elif icon_type == "document":
        w, h = 22, 28
        dx, dy = cx - w // 2, cy - h // 2
        draw.rectangle([dx, dy, dx + w, dy + h], outline=color, width=2, fill="#FFFFFF")
        draw.polygon([(dx + w - 7, dy), (dx + w, dy + 7), (dx + w - 7, dy + 7)], fill=COLOR_MUTED)
        for i in range(4):
            ly = dy + 8 + i * 5
            draw.line([dx + 4, ly, dx + w - 6, ly], fill=color, width=1)

    elif icon_type == "flag":
        draw.line([cx - 8, cy - 14, cx - 8, cy + 14], fill=color, width=2)
        draw.polygon([(cx - 8, cy - 12), (cx + 12, cy - 7), (cx - 8, cy - 2)], fill=accent)
        draw.ellipse([cx - 10, cy - 15, cx - 6, cy - 11], fill=color)

    elif icon_type == "globe":
        r = 12
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2, fill="#FFFFFF")
        draw.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=color, width=1)
        draw.line([cx, cy - r, cx, cy + r], fill=color, width=1)
        draw.line([cx - r, cy, cx + r, cy], fill=color, width=1)

    elif icon_type == "satellite":
        draw.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], outline=color, width=2, fill=accent)
        draw.rectangle([cx - 15, cy - 3, cx - 5, cy + 3], outline=color, width=1, fill="#D0D3D4")
        draw.rectangle([cx + 5, cy - 3, cx + 15, cy + 3], outline=color, width=1, fill="#D0D3D4")
        draw.line([cx, cy + 4, cx, cy + 12], fill=color, width=2)

def generate_image(output_path="entry.png"):
    img = Image.new("RGB", (WIDTH, HEIGHT), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Fonts
    font_masthead = ImageFont.truetype(FONT_TITLE, 44)
    font_sub = ImageFont.truetype(FONT_SERIF, 12)
    font_chip = ImageFont.truetype(FONT_SANS_BOLD, 10)
    font_headline = ImageFont.truetype(FONT_SERIF_BOLD, 15)
    font_detail = ImageFont.truetype(FONT_SERIF, 11.5)
    font_footer = ImageFont.truetype(FONT_SERIF, 11)

    # 1. Masthead
    title_text = "THE DAILY CHRONICLE"
    title_bbox = font_masthead.getbbox(title_text)
    title_w = title_bbox[2] - title_bbox[0]
    title_x = (WIDTH - title_w) // 2
    title_y = 20
    draw.text((title_x, title_y), title_text, fill=COLOR_RED, font=font_masthead)

    sub_text = "Saturday, 5 December 2026  ·  Global Intelligence Edition  ·  Vol. CXXIV No. 342"
    sub_bbox = font_sub.getbbox(sub_text)
    sub_w = sub_bbox[2] - sub_bbox[0]
    sub_x = (WIDTH - sub_w) // 2
    sub_y = 74
    draw.text((sub_x, sub_y), sub_text, fill=COLOR_INK, font=font_sub)

    # Double rule under masthead with vintage ornament style
    rule_y1 = 96
    rule_y2 = 100
    draw.line([36, rule_y1, WIDTH - 36, rule_y1], fill=COLOR_INK, width=2)
    draw.line([36, rule_y2, WIDTH - 36, rule_y2], fill=COLOR_INK, width=1)

    # 2. Grid setup (2 cols x 3 rows)
    margin_left = 36
    margin_top = 118
    content_width = WIDTH - (margin_left * 2) # 952
    col_gap = 20
    col_w = (content_width - col_gap) // 2   # 466

    row_gap = 16
    available_height = 975 - margin_top      # 857
    row_h = (available_height - (row_gap * 2)) // 3 # 275

    for idx, story in enumerate(STORIES):
        col = idx % 2
        row = idx // 2

        cx = margin_left + col * (col_w + col_gap)
        cy = margin_top + row * (row_h + row_gap)

        # Card outer border and background
        draw.rectangle([cx, cy, cx + col_w, cy + row_h], fill=COLOR_CARD_BG, outline="#D5D0C6", width=1)
        # Inner accent top bar
        draw.rectangle([cx, cy, cx + col_w, cy + 5], fill=story["chip_color"])

        pad = 14
        inner_x = cx + pad
        inner_y = cy + pad + 5
        inner_w = col_w - (pad * 2)

        # Region chip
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

        # Headline area with soft background banner box
        headline_y = inner_y + chip_h + 10
        headline_lines = wrap_text(story["headline"], font_headline, inner_w - 16)
        line_height_h = 20
        headline_box_h = len(headline_lines) * line_height_h + 12

        # Draw headline banner box
        draw.rectangle([inner_x, headline_y, inner_x + inner_w, headline_y + headline_box_h], fill=COLOR_BANNER_BG, outline="#E2DDD5", width=1)
        # Left accent stripe on headline box
        draw.rectangle([inner_x, headline_y, inner_x + 3, headline_y + headline_box_h], fill=story["chip_color"])

        curr_hy = headline_y + 6
        for line in headline_lines:
            draw.text((inner_x + 10, curr_hy), line, fill=COLOR_INK, font=font_headline)
            curr_hy += line_height_h

        # Detail text below headline box
        detail_y = headline_y + headline_box_h + 12
        detail_lines = wrap_text(story["detail"], font_detail, inner_w)
        line_height_d = 16.5
        curr_dy = detail_y
        for line in detail_lines:
            draw.text((inner_x, curr_dy), line, fill="#3A3A3A", font=font_detail)
            curr_dy += line_height_d

    # Footer rule & footer line
    footer_y = 980
    draw.line([margin_left, footer_y, WIDTH - margin_left, footer_y], fill=COLOR_INK, width=1)
    
    footer_text = "© 2026 The Daily Chronicle · All Rights Reserved · Vol. CXXIV · Published Worldwide Daily"
    footer_bbox = font_footer.getbbox(footer_text)
    footer_w = footer_bbox[2] - footer_bbox[0]
    footer_x = (WIDTH - footer_w) // 2
    draw.text((footer_x, footer_y + 6), footer_text, fill=COLOR_MUTED, font=font_footer)

    img.save(output_path, "PNG")
    print(f"Successfully generated refined {output_path}")

if __name__ == "__main__":
    generate_image()
