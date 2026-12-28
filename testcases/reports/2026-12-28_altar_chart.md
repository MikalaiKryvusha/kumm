# Altar price chart · rounding and phone delivery

28 December 2026 · [pending decision](../../interviews/interview_075_altar_power.md) · [calculator](../../interviews/altar-power.html). The owner has not chosen a formula. No change to the game.

## Work

Preserve the three uninterrupted curves after the 27 December objection to the join at 300. Check actual controls, exact prices, minimum charge, inactive work and rounding without changing the displayed scale or accepting a decision.

## Contour

Windows, Chrome via Playwright at 390 px, current offline d9 research and the existing private HTTPS server. The first page on port 50991 remains the older snapshot. The current page is on 50990 at /altar_power.html. Use the actual verified phone URL only in the chat. The current file digest starts with 6b6e166816f3.

## Runs

- 2026-12-28 14:27 Minsk. `node .work/coord31/altar.cjs` read the earlier response and switched to the 200–400 view. The body matched the archived input. No choice was submitted.
- 2026-12-28 14:30 Minsk. `node testcases/tools/altar_prices.cjs .work/coord31/altar_before.html` rejected 1562 instead of 1563 at I=413, S=125, P=6100. Further counterexamples below.
- 2026-12-28 14:32 Minsk. `node testcases/tools/altar_prices.cjs`, `node .work/coord31/migration31/world9/altar/check_page.cjs interviews/altar-power.html` and `node .work/coord31/altar_fixed.cjs`. Chrome opened the new private URL and compared the full response with the corrected source.

## Checks

Hygiene: 1,902,000 combinations from all slider values at four base prices, plus explicit boundaries. Integer quotient and remainder provide independent rational checks. Ordering and monotonicity held. The independent Decimal reference supplied 92 cases for all three curves.

Functional run: all 92 matched, including 59 through the browser inputs. Both 475,500-point rational grids matched. No JS errors. The served chart displayed 2033, 1031, 678 at 300 and 1605, 703, 422 at 400 with S=125. Its narrow layout stayed at 390 px. The chart keeps the original unrounded line shapes.

## Found

- Rounding the intermediate fraction in binary floating point lost a coin at exact halves. For P=6100 and S=5 at 533 the first variant must give 63. For P=200 and S=7 at 63 the square must give 25. Form the integer numerator before division. All products fit the exact integer range within the controls.
- An empty job has zero charge in the formula. The one-coin floor applies to paid work. The displayed price input still starts at one.

## Traces

The original, browser scripts, captures and independent oracle are in .work/coord31 and migration31/world9/altar. Delivery was checked through HTTPS on the machine. Device-side viewing and a final selection remain unconfirmed.

## Verdict

Pass for the corrected interview chart. Pending owner selection. No gameplay or release verdict.
