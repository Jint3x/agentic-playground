#!/usr/bin/env python3
"""Work out the general features of one presentation, straight from its file. The same file always gives the same values.

It needs only what every run keeps, so it can be changed and run again on old presentations at any time.
Of everything that can be counted on a slide, it keeps the value of each slide and the average, middle, lowest and highest.

Usage: features.py KIT_FOLDER presentation.pptx facts.json from_pictures.json SLIDES_FOLDER features.json
"""
import collections
import io
import json
import pathlib
import resource
import statistics
import sys

KIT = pathlib.Path(sys.argv[1]) if __name__ == "__main__" else pathlib.Path("experiment-kit")
sys.path[:0] = [str(KIT), str(pathlib.Path(__file__).resolve().parent)]  # Needed because of python3 -I.

from PIL import Image  # noqa: E402
from pptx import Presentation  # noqa: E402

from colors import family_of, is_dark  # noqa: E402
from details import NS, Page, contrast, text_pieces  # noqa: E402

PICTURE = "{http://schemas.openxmlformats.org/presentationml/2006/main}pic"
EMBEDDED = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"
FEWEST_SLIDES = 3  # A color family counts as an accent from this many slides on.
MEMORY = 4 << 30
LINES = ("line", "straightConnector1", "bentConnector2", "bentConnector3", "bentConnector4", "bentConnector5",
         "curvedConnector2", "curvedConnector3", "curvedConnector4", "curvedConnector5")
LARGEST_IMAGE = 60_000_000  # Pixels. Anything above is not opened.


def numbers(values):
    """Describe one value per slide."""
    if not values:
        return {"average": None, "middle": None, "lowest": None, "highest": None, "total": 0, "each_slide": []}
    return {"average": round(statistics.mean(values), 1), "middle": round(statistics.median(values), 1),
            "lowest": min(values), "highest": max(values), "total": sum(values), "each_slide": values}


def shares(counter, most=8):
    total = sum(counter.values())
    return {str(name): round(amount / total, 3) for name, amount in counter.most_common(most)} if total else {}


def weighted(pieces, name):
    """Count a property of the text by the number of characters that have it."""
    counter = collections.Counter()
    for piece in pieces:
        for style, length in piece["stretches"]:
            counter[style[name]] += length
    return counter


def per_slide(slides, items):
    counter = collections.Counter(items)
    return numbers([counter[number] for number in range(1, slides + 1)])


def is_photo(data):
    """Tell a photo from a drawing saved as an image: a photo has very many different colors."""
    try:
        with Image.open(io.BytesIO(data)) as image:
            if image.width * image.height > LARGEST_IMAGE:
                return False
            small = image.convert("RGB").resize((96, 96), Image.BILINEAR).tobytes()
    except (OSError, ValueError, Image.DecompressionBombError):
        return False
    return len({tuple(value >> 3 for value in small[place:place + 3]) for place in range(0, len(small), 3)}) > 400


def image_files(pages):
    """Every image on the slides. Goes by the element, because photos in placeholders are easy to miss otherwise."""
    for page in pages:
        for node in page.slide._element.iter(PICTURE):
            link = node.find(".//a:blip", NS)
            name = link.get(EMBEDDED) if link is not None else None
            part = page.slide.part.related_part(name) if name in page.slide.part.rels else None
            yield {"slide": page.number, "photo": bool(part) and is_photo(part.blob)}


def theme_colors(facts):
    return [facts["theme"]["colors"].get(f"accent{number}") for number in range(1, 7)]


def chart_colors(page, shape, accents):
    """Return the color of each series, or of each slice. Without a color of its own, a chart takes the theme's accents in turn."""
    plot = shape.chart._chartSpace
    series, found = plot.findall(".//c:ser", NS), []
    by_point = plot.find(".//c:pieChart", NS) is not None or plot.find(".//c:doughnutChart", NS) is not None

    def color_of(holder):
        return holder is not None and (page.look.color(holder) or page.look.color(holder.find("a:ln", NS)))

    for place, one in enumerate(series):
        own = color_of(one.find("c:spPr", NS))
        points = {int(point.find("c:idx", NS).get("val")): color_of(point.find("c:spPr", NS)) for point in one.findall("c:dPt", NS)}
        values = len(one.findall("c:val//c:pt", NS))
        if by_point:
            found += [points.get(slot) or own or accents[slot % 6] for slot in range(values)]
        else:
            found += sorted({points.get(slot) or own or accents[place % 6] for slot in range(max(values, 1))} - {None})
    return [color for color in found if color]


def drawn_fill(page, shape, picture):
    """Find the main color of a table's rows below the first in the drawn slide, for cells whose fill comes from a table style."""
    first = shape.table.rows[0].height
    box = (shape.left, shape.top + first, shape.left + shape.width, shape.top + shape.height)
    with Image.open(picture) as image:
        scale = image.width / page.size[0]
        colors = image.convert("RGB").crop([round(edge * scale) for edge in box]).getcolors(1 << 24)
    return "#%02X%02X%02X" % max(colors)[1] if colors else None


# PowerPoint's "No Style, No Grid" and "No Style, Table Grid". They fill no cell, so the slide shows through.
STYLES_WITHOUT_FILL = {"{2D5ABB26-0587-4C30-8999-92F81FD0307C}", "{5940675A-B579-460E-94D1-54222C63F5DA}"}


def table_colors(page, shape, accents, picture):
    """Return the fill and text color of each cell, for the first row and the others. "left to the table style" stays as None."""
    grid, cells = shape._element.find(".//a:tbl", NS), []
    settings = grid.find("a:tblPr", NS)
    style = settings.findtext("a:tableStyleId", namespaces=NS) if settings is not None else None
    styled_header = style is not None and settings.get("firstRow") == "1"
    for place, row in enumerate(grid.iterfind("a:tr", NS)):
        for cell in row.iterfind("a:tc", NS):
            look = cell.find("a:tcPr", NS)
            clear = look is not None and look.find("a:noFill", NS) is not None
            fill = page.ground if clear else page.look.color(look) or (page.ground if style in STYLES_WITHOUT_FILL else None)
            texts = [style for style in cell.iterfind(".//a:rPr", NS) if style.find("a:solidFill", NS) is not None]
            # PowerPoint's usual table styles fill the first row with the first accent color.
            if not fill:
                fill = (accents[0] if styled_header else None) if place == 0 else drawn_fill(page, shape, picture)
            cells.append({"header": place == 0, "fill": fill,
                          "text": page.look.color(texts[0]) if texts else None})
    return cells


def color_features(facts, pages, drawn, pieces):
    area, without_ground = collections.Counter(), collections.Counter()
    for page, colors in zip(pages, drawn["solid_colors_by_area"]):
        for color, share in colors.items():
            area[color] += share / len(pages)
            without_ground[color] += 0 if color == page.ground else share / len(pages)
    slides_with, shades = collections.defaultdict(set), collections.defaultdict(collections.Counter)
    for page in facts["pages"]:
        for item in page["objects"]:
            for color in {item.get(name) for name in ("fill", "line", "text_color")}:
                if isinstance(color, str) and color.startswith("#") and (family := family_of(color)):
                    slides_with[family].add(page["slide"])
                    shades[family][color] += 1
    accents = [{"family": family, "color": shades[family].most_common(1)[0][0], "slides": len(slides_with[family])}
               for family in sorted(slides_with, key=lambda name: (-len(slides_with[name]), name)) if len(slides_with[family]) >= FEWEST_SLIDES]
    grounds = ["picture or gradient" if not page.ground.startswith("#") else "dark" if is_dark(page.ground) else "light" for page in pages]
    ratios = collections.defaultdict(list)
    for piece in pieces:
        if piece["color"] and piece["ground"]:
            ratios[piece["slide"]].append((contrast(piece["color"], piece["ground"]), len(piece["text"])))
    checked = [entry for found in ratios.values() for entry in found]
    return {
        "colors_by_area": {"share_of_all_slides": {color: round(share, 3) for color, share in area.most_common(10)},
                           "without_backgrounds": {color: round(share, 3) for color, share in without_ground.most_common(10) if share}},
        "accent_colors": {"count": len(accents), "colors": accents},
        "backgrounds": {"slides": dict(collections.Counter(grounds)), "colors": dict(collections.Counter(page.ground for page in pages)), "each_slide": grounds},
        "contrast": {**numbers([round(min(value for value, _ in ratios[number]), 1) for number in sorted(ratios)]),
                     "about": "the lowest contrast on each slide, from 1 to 21",
                     "share_of_text_below_4.5": round(sum(size for value, size in checked if value < 4.5) / sum(size for _, size in checked), 3) if checked else None},
    }


def text_features(facts, pieces, slides):
    titles = [piece for piece in pieces if piece["title"] and not piece["small_place"]]
    inner = [piece for piece in titles if piece["slide"] > 1] or titles
    body = [piece for piece in pieces if not piece["title"] and not piece["small_place"]]
    words = collections.Counter()
    for piece in titles:
        words[piece["slide"]] += len(piece["text"].split())

    def font(chosen):
        points = [style["points"] for piece in chosen for style, length in piece["stretches"] for _ in range(length)]
        return {"font": next(iter(shares(weighted(chosen, "font"))), None), "points": round(statistics.median(points), 1) if points else None,
                "fonts": shares(weighted(chosen, "font")), "sizes": shares(weighted(chosen, "points"))}

    return {
        "words": numbers([page["words"] for page in facts["pages"]]),
        "title_words": numbers([words[number] for number in sorted(words)]) | {"slides_with_title": len(words)},
        "bullets": per_slide(slides, (piece["slide"] for piece in body if piece["bullet"] and piece["bullet"] != "number")),
        "numbered_items": per_slide(slides, (piece["slide"] for piece in body if piece["bullet"] == "number")),
        "note_words": numbers([page["words_in_notes"] for page in facts["pages"]]),
        "title_font": font(inner),
        "body_font": font([piece for piece in body if piece["points"] >= 14] or body),
        "font_count": {"count": len(weighted(pieces, "font")), "fonts": shares(weighted(pieces, "font"))},
        "size_count": {"count": len(weighted(pieces, "points")), "sizes": shares(weighted(pieces, "points"), 20)},
        "alignment": {"titles": shares(collections.Counter(piece["align"] for piece in inner)),
                      "other_text": shares(collections.Counter(piece["align"] for piece in body))},
    }


def content_features(facts, pages, pictures):
    accents, slides = theme_colors(facts), len(pages)
    images = list(image_files(pages))
    charts, tables, shapes, lines = [], [], collections.Counter(), collections.Counter()
    for page in pages:
        for shape in page.shapes:
            node = shape._element
            form = node.find("p:spPr/a:prstGeom", NS)
            if getattr(shape, "has_chart", False):
                colors = chart_colors(page, shape, accents)
                charts.append({"slide": page.number, "kind": str(shape.chart.chart_type).split(" ")[0].lower(), "colors": colors, "behind": page.ground})
            elif getattr(shape, "has_table", False):
                tables.append({"slide": page.number, "behind": page.ground, "cells": table_colors(page, shape, accents, pictures[page.number - 1])})
            elif node.tag.endswith("}cxnSp") or form is not None and form.get("prst") in LINES:
                lines[page.number] += 1
            elif node.tag.endswith("}sp") and (page.paint(shape)[0] != "none" or page.look.color(node.find("p:spPr/a:ln", NS))):
                shapes[page.number] += 1
    in_charts = collections.Counter()
    for chart in charts:
        for color in set(chart["colors"]):
            in_charts[color] += 1

    def in_tables(name, header):
        return shares(collections.Counter(cell[name] or "left to the table style" for table in tables for cell in table["cells"] if cell["header"] == header))

    return {
        "photos": per_slide(slides, (image["slide"] for image in images if image["photo"])),
        "other_images": per_slide(slides, (image["slide"] for image in images if not image["photo"])),
        "charts": {"count": len(charts), "kinds": dict(collections.Counter(chart["kind"] for chart in charts)), "slides": [chart["slide"] for chart in charts]},
        "chart_colors": {"charts_with_color": dict(in_charts.most_common()), "families": dict(collections.Counter(
            family for chart in charts for family in {family_of(color) or "black, gray or white" for color in chart["colors"]}).most_common()),
            "behind": dict(collections.Counter(chart["behind"] for chart in charts)), "each_chart": charts},
        "tables": {"count": len(tables), "slides": [table["slide"] for table in tables]},
        "table_colors": {"first_row": in_tables("fill", True), "other_rows": in_tables("fill", False), "first_row_text": in_tables("text", True),
                         "other_text": in_tables("text", False), "behind": dict(collections.Counter(table["behind"] for table in tables)), "each_table": tables},
        "shapes": per_slide(slides, shapes.elements()),
        "lines": per_slide(slides, lines.elements()),
    }


def main():
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY, MEMORY))
    presentation = Presentation(sys.argv[2])
    facts, drawn = (json.loads(pathlib.Path(name).read_text()) for name in sys.argv[3:5])
    pages = [Page(presentation, slide, number) for number, slide in enumerate(presentation.slides, 1)]
    pieces = [piece for piece in text_pieces(pages) if not piece["from_layout"]]
    found = {"slides": {"count": len(pages)}, **text_features(facts, pieces, len(pages)), **color_features(facts, pages, drawn, pieces), **content_features(facts, pages, sorted(pathlib.Path(sys.argv[5]).glob("slide-*.png")))}
    pathlib.Path(sys.argv[6]).write_text(json.dumps(found, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
