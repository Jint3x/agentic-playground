# Overview: 10 things about Claude's default slides

`overview.pdf` is the finished document, 14 pages. The other files make it. It covers the first 30 presentations, without the PowerPoint skill. For all 60, see the [paper](../paper/).

Corrected on 23 December 2026: page 4 now says that the fonts may come from our setup.

| File | What |
| --- | --- |
| `extract.py` | Collects the numbers and slide pictures: `python3 extract.py RESULTS_FOLDER` (needs Pillow) |
| `data.json` | The numbers it collected, one block per presentation |
| `img/` | The slide pictures it collected, and the picture on the cover |
| `build.py`, `style.css` | Draw the charts and make the PDF: `python3 build.py` (needs Chrome or Chromium) |
| `overview.html` | The same pages for a browser |
| `fonts/` | Archivo, under the SIL Open Font License |

The quotes on page 11 and the note on page 10 were copied by hand from the presentations. All other results come from `data.json`, apart from a few counts written into the text of `build.py`.

Photos on the slides: Carol M. Highsmith Archive, Library of Congress. No known restrictions on publication.
