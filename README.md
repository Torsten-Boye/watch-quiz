# watch-quiz

Rolex quiz: 20 random watches, 6 answers each, result at the end. Open `index.html` in a browser.

## Data

- `images/watch1` to `watch200`: the watch on white, 800×1180. `.png` files are studio renders,
  `.jpg` files are photos of actual pre-owned watches.
- `watches.json`: the data for each watch, its source page and 6 answers (one has `"correct": true`).
- `watches.js`: the same data, loaded by the app so it works without a web server.
- `make_answers.py`: after editing a watch in `watches.json`, run `python3 make_answers.py`
  to rebuild the answers and `watches.js`.

## Sources and limits

| Watches | Source |
|---|---|
| 1–100 | betteridge.com (Official Rolex Jeweler), collected 30 December 2026 |
| 101–200 | kingsignwatch.com (Official Rolex Retailer), swisswatchexpo.com and, for the Kermit, bobswatches.com (pre-owned dealers), collected 30 December 2026 |

- `strapMaterialSource` shows whether the strap material was listed on the page or derived
  (metal bracelets from the case material, Oysterflex from its design).
- For pre-owned watches the dealers' descriptions were shortened by hand. "Aluminium insert" on
  older bezels is general Rolex knowledge, not taken from the listing.
- `nickname` is collector slang, not a Rolex name; it is `null` when a watch has no common one.
- All images were reviewed against their data. `watch79` and `watch95` are pictured on Oysterflex although
  the source page lists a metal bracelet; the data follows the image.
- The images belong to Rolex and the dealers. Keep this private unless you have permission to publish them.
