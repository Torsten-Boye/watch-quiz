# watch-quiz

Rolex quiz: 20 random watches, 6 answers each, result at the end. Open `index.html` in a browser.

## Data

- `images/watch1.png` … `watch100.png`: studio renders on white (800×1180).
- `watches.json`: the data for each watch, its source page and 6 answers (one has `"correct": true`).
- `watches.js`: the same data as `watches.json`, loaded by the app so it works without a web server.
  After editing the JSON, regenerate it:

      (printf 'window.WATCHES = '; cat watches.json; echo ';') > watches.js

## Sources and limits

- `nickname` is collector slang, not a Rolex name; it is `null` when a watch has no common one.

- Specs and images were collected on 30 December 2026 from product pages at betteridge.com, an Official Rolex Jeweler.
- `strapMaterialSource` shows whether the strap material was listed on the page or derived
  (metal bracelets from the case material, Oysterflex from its design).
- All 100 images were reviewed against their data. `watch79` and `watch95` are pictured on Oysterflex although
  the source page lists a metal bracelet; the data follows the image.
- The images are Rolex's copyright. Keep this private unless you have permission to publish them.
