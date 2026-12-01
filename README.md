# Pipeline and call sheet

**Tap to call, log the outcome: https://mikeliddy11.github.io/pipeline/**

That page is the working surface. Every row has the business name opening its Google
listing, the number as a tap-to-call link, a Demo link where one exists, and a Log
button that records the outcome, a note, a next action and a follow-up date.

`lead-sheet.csv` is the raw data behind that page, regenerated from the 1 December
browser scrub. It carries `google_listing` and `dial_link` columns so a spreadsheet
auto-links the listing, but a CSV cannot dial. Use the page for calling.

## Current state, 1 December

- 113 leads, every one re-checked in a real browser
- 47 with no website on their Google listing (call first)
- 11 with a website confirmed dead (expired, not resolving, or a blank page)
- 12 with a possible site that could not be confirmed
- 43 with a working site (kept for reference, not a fit for the no-website pitch)

## Rules that produced this data

- A "dead site" claim is only allowed after loading the site in a real browser.
  An HTTP probe reports Cloudflare-protected sites as broken, which was wrong
  8 times out of 20 on 1 December.
- The safe opener is "I could not find a website for you", never "your site is dead",
  unless the browser confirmed 404, NXDOMAIN, expired hosting or a blank page.
