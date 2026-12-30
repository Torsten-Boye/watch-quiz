# watch-quiz

Rolex quiz in English or Danish: 1–200 random watches, 6 answers each, result at the end. Open `index.html` in a browser.

The start page sets the number of questions (1–200, default 10, buttons step by 10) and the language
(English or Dansk). Danish wording for the app is in `index.html` (`TEXT`), for the watch data in `da.js`.
Add a line to `da.js` when a watch gets a new material, bezel, strap or dial text.

## Data

- `images/watch1` to `watch200`: the watch on white, 800×1180. `.png` files are studio renders,
  `.jpg` files are photos of actual pre-owned watches.
- `watches.json`: the data for each watch, its source page and 6 answers (one has `"correct": true`).
- `watches.js`: the same data, loaded by the app so it works without a web server.
- `make_answers.py`: after editing a watch in `watches.json`, run `python3 make_answers.py`
  to rebuild the answers and `watches.js`.

## Prices

Shown with the correct answer, in DKK, as of 30 December 2026. They do not update by themselves.

- `newPrice`: list price at Knud Pedersen or Bucherer (Danish Rolex dealers); `null` if neither lists the reference.
- `usedPrice`: approximate, rounded to 500 kr. `usedPriceSource` says where it came from: Danish used listings
  (finduret.dk), otherwise US pre-owned listings (SwissWatchExpo, Bob's) converted at 7.0546 DKK per USD.
  US prices exclude Danish VAT and import costs. A figure covers the reference number, so dial variants share it.

## Sources and limits

| Watches | Source |
|---|---|
| 1–100 | mostly betteridge.com (Official Rolex Jeweler) |
| 101–200 | kingsignwatch.com (Official Rolex Retailer), swisswatchexpo.com and, for the Kermit, bobswatches.com (pre-owned dealers) |
| 18 replacements | kingsignwatch.com and betteridge.com |

Each watch's `source` field names its page. Collected and checked 30 December 2026. Data was compared with other
official retailers (kingsignwatch.com, betteridge.com, benbridge.com) or a second dealer (bobswatches.com) where
they list the same watch. It has not been checked against rolex.com, which refuses automated access.

- `strapMaterialSource` shows whether the strap material was listed on the page or derived
  (metal bracelets from the case material, Oysterflex from its design).
- For pre-owned watches the dealers' descriptions were shortened by hand. "Aluminium insert" on
  older bezels is general Rolex knowledge, not taken from the listing.
- `nickname` is collector slang, not a Rolex name; it is `null` when a watch has no common one.
- All images were reviewed against their data.
- Wrong answers only use case sizes the model was never made in (`NEVER_MADE` in `make_answers.py`). The app's
  explanations list the real sizes (`SIZES` in `index.html`). Keep the two in step.
- The images belong to Rolex and the dealers. Keep this private unless you have permission to publish them.
