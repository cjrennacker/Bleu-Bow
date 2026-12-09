# Bleu Bow Laundry Co. website (Bleubow.com)

Static site for GitHub Pages. No build step. Colors: #313988 and white only (red/green appear only in form alerts).

## Publish
1. Push this folder to a GitHub repo, Settings > Pages > deploy from the main branch root.
2. `CNAME` already says Bleubow.com. Point the domain's DNS to GitHub Pages and tick "Enforce HTTPS".

## Typefaces
Add licensed Roca files to `assets/fonts/` (see the README there). Roca is the only typeface on the site.

## Photos
Each lifestyle slot looks for a file in `assets/img/photos/` (home-hero.jpg, home-2.jpg, home-3.jpg, home-4.jpg, home-emily.jpg, about-bleu.jpg, about-emily.jpg, about-3.jpg, about-4.jpg, about-5.jpg, services-1.jpg).
Laundry Journal covers: journal-care-symbols.jpg, journal-prep-pickup.jpg, journal-verrado-pickup.jpg (16:9). They show on the journal cards, the Contact page summaries and the top of each post. Until a file exists, a labeled placeholder shows.

## Intake form backend
1. Create a Google Sheet. Extensions > Apps Script. Paste `apps-script/Code.gs`.
2. Project Settings > Script properties: `SQUARE_ACCESS_TOKEN`, `SQUARE_LOCATION_ID` (optional: `SQUARE_ENV`, `FALLBACK_PAY_URL`, `OWNER_EMAIL`).
3. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Authorize.
4. Paste the web app URL into `ENDPOINT` in `assets/js/schedule.js`.
Service numbers start at 1002 and the server re-checks the price, so the receipt always matches.

## Prices
`assets/js/pricing.js` (site) and the `PRICING` block in `Code.gs` (server). Change both.

## Stripe direction
Diagonal by default (as on the door hangers). For true horizontal stripes set `--stripe-angle: 0deg` in `styles.css`.

## Pages
Home, About, Services, Contact, Schedule Pickup, FAQ, Laundry Journal (3 posts), Terms of Service, Terms of Use, Privacy Policy, Disclaimers, 404. Edit copy in `_work/build.py` and run `python3 _work/build.py` to regenerate, or edit the HTML directly.
The four legal pages are drafts. Have an attorney review them before launch.

## Map
If the map shows a 403 "access blocked" message, you are likely opening the page straight from a folder (file://). OpenStreetMap requires a referrer, which a hosted page (GitHub Pages) or `python3 -m http.server` sends. `assets/js/map.js` draws a 20 mile circle (radius in miles at the top of the file) around Verrado with Leaflet, bundled in `assets/vendor/`.

## Repeat pickups
The form records weekly, every other week or monthly plus the client's consent to automatic charges. `Code.gs` sends one payment link per order, so true recurring charges need Square card on file or Subscriptions.
