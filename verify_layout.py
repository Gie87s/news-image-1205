#!/usr/bin/env python3
import os
from PIL import ImageFont
from build_image import STORIES, WIDTH, FONT_SERIF, FONT_SERIF_BOLD, FONT_SANS_BOLD, wrap_text

def verify():
    font_chip = ImageFont.truetype(FONT_SANS_BOLD, 10)
    font_headline = ImageFont.truetype(FONT_SERIF_BOLD, 15)
    font_detail = ImageFont.truetype(FONT_SERIF, 11.5)

    # Grid geometry (must match build_image.py)
    margin_left = 36
    margin_top = 118
    content_width = WIDTH - (margin_left * 2)
    col_gap = 20
    col_w = (content_width - col_gap) // 2

    row_gap = 16
    available_height = 975 - margin_top
    row_h = (available_height - (row_gap * 2)) // 3

    all_passed = True

    for idx, story in enumerate(STORIES):
        pad = 14
        inner_w = col_w - (pad * 2)

        # Chip height
        chip_text = story["region"]
        chip_bbox = font_chip.getbbox(chip_text)
        chip_th = chip_bbox[3] - chip_bbox[1]
        chip_pady = 4
        chip_h = chip_th + chip_pady * 2

        # Headline box height
        headline_lines = wrap_text(story["headline"], font_headline, inner_w - 16)
        line_height_h = 20
        headline_box_h = len(headline_lines) * line_height_h + 12

        # Detail height
        detail_lines = wrap_text(story["detail"], font_detail, inner_w)
        line_height_d = 16.5
        detail_total_h = len(detail_lines) * line_height_d

        # Total content height inside card
        # Structure: top accent(5) + pad(14) + chip_h + space(10) + headline_box_h + space(12) + detail_total_h + pad(14)
        top_offset = 5 + pad
        bottom_pad = pad
        spacing_after_chip = 10
        spacing_after_headline_box = 12

        content_height = top_offset + chip_h + spacing_after_chip + headline_box_h + spacing_after_headline_box + detail_total_h + bottom_pad

        # Available card height is row_h
        if content_height <= row_h:
            print(f"PASS: Card {idx+1} ({story['region']}) - content height {content_height:.1f}px fits card height {row_h}px")
        else:
            print(f"FAIL: Card {idx+1} ({story['region']}) - content height {content_height:.1f}px exceeds card height {row_h}px")
            all_passed = False

    if all_passed:
        print("All 6 refined cards passed layout verification successfully!")
        exit(0)
    else:
        print("Layout verification failed!")
        exit(1)

if __name__ == "__main__":
    verify()
