#!/usr/bin/env python3
"""Check one presentation against the style rules of the PowerPoint skill that can be read from the file.

It works on any saved presentation, with or without the skill. The file is only read as data.

Usage: rules.py KIT_FOLDER presentation.pptx features.json rules.json
"""
import io
import json
import pathlib
import sys

KIT = pathlib.Path(sys.argv[1])
sys.path[:0] = [str(KIT), str(pathlib.Path(__file__).resolve().parent)]

from PIL import Image  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE_TYPE  # noqa: E402

from details import NS, Page, text_pieces  # noqa: E402
from reading import box_of, parts_of  # noqa: E402

INCH = 914400
THIN = 0.12 * INCH  # Stripes and lines are thinner than this.


def painted(page, shape):
    """The color a shape shows, by its fill or its line."""
    kind, color, _ = page.paint(shape)
    if kind not in {"none", "group"}:
        return color or kind
    return page.look.color(shape._element.find("p:spPr/a:ln", NS))


def drawn(page):
    for shape in page.inherited + page.shapes:
        box = box_of(shape)
        if box and shape.shape_type != MSO_SHAPE_TYPE.GROUP and not getattr(shape, "has_chart", False) and not getattr(shape, "has_table", False):
            yield shape, box


def line_under_title(page, titles):
    """A thin line or bar that starts below the title's text and at most 0.35 inches below its box, and is as wide as a tenth of the slide at most of its own left edge."""
    for left, top, width, height in titles:
        for shape, (x, y, w, h) in drawn(page):
            if h <= 0.08 * INCH and w >= 0.4 * INCH and painted(page, shape) and top + 0.5 * height <= y <= top + height + 0.35 * INCH and x < left + width and x + w > left:
                return True
    return False


def stripes(page):
    """Count thin bars along the edge of the slide or of a larger box, which the skill calls accent stripes."""
    boxes = [(shape, box) for shape, box in drawn(page) if page.paint(shape)[0] not in {"none", "group"} or painted(page, shape)]
    wide, high = page.size
    slide, card = False, False
    for shape, (x, y, w, h) in boxes:
        if page.paint(shape)[0] in {"none", "group", "picture"}:
            continue
        near = 0.03 * INCH
        if w <= 0.35 * INCH and h >= 0.9 * high and (x <= near or x + w >= wide - near) or h <= 0.35 * INCH and w >= 0.9 * wide and (y <= near or y + h >= high - near):
            slide = True
        for other, (a, b, c, d) in boxes:
            if other is shape or c * d < 4 * w * h or c * d >= 0.9 * wide * high:
                continue
            beside = w <= THIN and h >= 0.8 * d and abs(y - b) <= 0.12 * INCH and min(abs(x - a), abs(x + w - a - c), abs(x + w - a)) <= near
            along = h <= THIN and w >= 0.8 * c and abs(x - a) <= 0.12 * INCH and min(abs(y - b), abs(y + h - b - d), abs(y + h - b)) <= near
            if beside or along:
                card = True
        texts = [box_of(other) for other in page.shapes if other is not shape and other.has_text_frame and other.text_frame.text.strip()]
        if 0.03 * INCH <= w <= 0.2 * INCH and h >= 0.6 * INCH and any(box and -near <= box[0] - x - w <= 0.35 * INCH and min(y + h, box[1] + box[3]) - max(y, box[1]) >= 0.6 * h for box in texts):
            card = True  # A bar beside a block of text, for example beside a quotation.
    return slide, card


def has_visual(page):
    """A picture, chart, table, a drawn shape without text that is no thin line, or at least three filled or outlined shapes, which is what a diagram or a row of cards looks like."""
    if photos_on(page):  # Also as the background.
        return True
    painted_shapes = 0
    for shape in page.inherited + page.shapes:
        if getattr(shape, "has_chart", False) or getattr(shape, "has_table", False) or shape._element.tag.endswith("}pic"):
            return True
        box = box_of(shape)
        if not box or page.share(shape) >= 0.9 or shape.shape_type == MSO_SHAPE_TYPE.GROUP or not painted(page, shape):
            continue
        painted_shapes += 1
        if min(box[2:]) > THIN and not (shape.has_text_frame and shape.text_frame.text.strip()):
            return True
    return painted_shapes >= 3


def photos_on(page):
    """Count the photos, also one that is the slide's background, which features.py leaves out. A photo has very many different colors.

    The limit is 250 colors, because one of the supplied photos is very dark. That is also what the first series used for bread.
    """
    found = 0
    for part in (page.slide, page.slide.slide_layout):
        for link in part._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
            name = link.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
            if name not in part.part.rels:
                continue
            try:
                with Image.open(io.BytesIO(part.part.related_part(name).blob)) as image:
                    small = image.convert("RGB").resize((96, 96), Image.BILINEAR).tobytes()
            except OSError:
                continue
            found += len({tuple(value >> 3 for value in small[place:place + 3]) for place in range(0, len(small), 3)}) > 250
    return found


def is_beige(color):
    """A light, warm neutral such as F5F5DC or FAF0E6, but not white or a clean gray."""
    if not color.startswith("#"):
        return False
    red, green, blue = (round(255 * part) for part in parts_of(color))
    return min(red, green, blue) >= 200 and red >= green >= blue and 6 <= red - blue <= 60


def main():
    presentation = Presentation(sys.argv[2])
    features = json.loads(pathlib.Path(sys.argv[3]).read_text())
    pages = [Page(presentation, slide, number) for number, slide in enumerate(presentation.slides, 1)]
    pieces = [piece for piece in text_pieces(pages) if not piece["from_layout"]]
    found = {"line_under_title": [], "stripe_at_slide_edge": [], "stripe_on_box": [], "beige_background": [], "only_text": [], "title_in_placeholder": [], "title_ends_with_period": [], "large_figure": []}
    for page in pages:
        titles = [piece for piece in pieces if piece["slide"] == page.number and piece["title"] and not piece["small_place"]]
        slide, card = stripes(page)
        places = [place for shape in page.shapes if (place := shape._element.find("p:nvSpPr/p:nvPr/p:ph", NS)) is not None]
        for name, true in (("line_under_title", line_under_title(page, {tuple(piece["box"]) for piece in titles})), ("stripe_at_slide_edge", slide), ("stripe_on_box", card),
                           ("beige_background", is_beige(page.ground)), ("only_text", not has_visual(page)),
                           ("title_in_placeholder", any(place.get("type") in {"title", "ctrTitle"} for place in places)),
                           ("large_figure", any(piece["slide"] == page.number and not piece["title"] and piece["points"] >= 28 and 2 <= len(piece["text"]) <= 15 and any(map(str.isdigit, piece["text"])) for piece in pieces)),
                           ("title_ends_with_period", bool(titles) and titles[-1]["text"].rstrip().endswith("."))):
            if true:
                found[name].append(page.number)
    body = [piece for piece in pieces if not piece["title"] and not piece["small_place"]]
    letters = sum(len(piece["text"]) for piece in body) or 1
    theme = pages[0].look.theme
    result = {"slides": len(pages), "slides_where": found,
              "photos": sum(photos_on(page) for page in pages), "title_points": features["title_font"]["points"], "body_points": features["body_font"]["points"],
              "share_of_body_text_below_14": round(sum(len(piece["text"]) for piece in body if piece["points"] < 14) / letters, 3),
              "smallest_text": min((piece["points"] for piece in pieces), default=None),
              "theme": {"name": theme["name"], "fonts": [theme["heading_font"], theme["body_font"]], "colors": theme["colors"]},
              "sections": len(presentation.part._element.findall(".//p14:section", NS)),
              "layouts_used": len({page.slide.slide_layout.name for page in pages})}
    pathlib.Path(sys.argv[4]).write_text(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
