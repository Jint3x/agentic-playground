# Saving: what to know when reading the results

Written on 22 December 2026. Times are UTC. The numbers are in `README.md` and `data.csv`.

- **Run.** Started 19:33, finished 19:41, six of six at the first try. No judge had to be replaced.
- **Judges.** All three gave the same number on all 84 counts. That shows they repeat each other, not that the counts are right.
- **Checked against the slide pictures:** icons, slides that start a new part, picture positions, charts, tables and photos fit in all six.
- **Accent colors are counted too low, mostly for the plain task.** The script reads only colors set directly on shapes and text. It leaves out charts and tables, and it takes very dark tones such as #1E5B4A for black. `full_plain` therefore has "0", although green and orange run through it. Don't compare this row between the tasks. "Most used colors, by area" and "Colors in charts" are not affected.
- **Two contrast values are wrong readings.** `basic_list` slide 7 (1.0) is white text on blue, and `full_list` slide 18 (1.1) is a blue link. Both are easy to read. The script missed the blue fill and the link color. The averages for these two are therefore slightly too low.
- **Diagrams and boxes may not be counted alike across presentations.** A formula such as "$1,000 x 5% x 1 year = $50" is on slide 4 of `full_plain`, `middle_plain`, `basic_plain` and `middle_list`. The totals suggest it counted as a diagram only in `full_plain`. A judge only gives a total, so this is read from the totals and the pictures.
- **List and plain differ in more than the list.** The plain task also leaves out the audience, the installed tools and the photos. All six builders found and used the three photos anyway.
- **Cost.** $10.68 at API prices: $7.36 for the builders and $3.31 for the judges.
