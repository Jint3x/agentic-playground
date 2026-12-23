# Notes on bread

All six were built and judged on the first try. Two things in the measured values were corrected afterwards, by running the measuring script again on the saved files.

**Corrected**
1. **Table colors** (`bread_full_plain`, `bread_basic_plain`): the first rows of tables without a fill were reported as the accent color. They are white in the slides. The shared `features.py` was corrected.
2. **Photos** (all six): the script missed the dark flour mill photo, because it asks for more than 400 different colors and this photo has 287. Bread was measured with 250 instead. The shared `features.py` still has 400, so running it again on bread gives one photo too few. The supplied photos of the other four topics all have more than 400.

**Not corrected, read with care**
- **Lowest contrast:** 1.0 (`bread_basic_list`, slides 1 and 17) and 1.2 (`bread_full_list`, slide 18) can't be right. The text is easy to read in the pictures. These values pull down the averages.
- **Backgrounds:** a title slide with a full-size photo is counted as picture, dark or light, depending on how the builder placed the photo.
- **A drawn chart:** the temperature bars on slide 10 of `bread_full_plain` are plain shapes, so the script doesn't count them as a chart, and the judges' total suggests they didn't count them as a diagram.

The slide pictures in this folder have a small origin tag that the project folder adds. Their pixels are identical to the ones the judges saw.
