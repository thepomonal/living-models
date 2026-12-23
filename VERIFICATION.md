# Morphogenesis — Release Verification

- Simulation build: 2026-12-17.5
- Test date: 2026-12-18
- Test platform: Fedora Linux
- Method: Manual browser acceptance testing

## Passed checks

- [x] Opens directly from local HTML
- [x] Operates with browser networking disabled
- [x] No unexpected network requests
- [x] Pointer interaction
- [x] Keyboard interaction
- [x] All four pattern regimes
- [x] Information panel operation
- [x] Console banner rendering
- [x] Developer console commands
- [x] No unexpected JavaScript errors

## Artifact fingerprint

590ef86cedd8b969ea9f0a45b743bda65413edd8cc24ff9ab37679999cc279cd  morphogenesis.html

## Touch-interaction review candidate

`morphogenesis-touch-candidate.html` is a separate, standalone review candidate,
not a replacement for the approved original. It derives from PR #5's primer
candidate at commit `0bb0a10676b61b5a5ab77bf49cc729b6437d3698`; the six slides
are unchanged. Its SHA-256 is
`884f7b2204f3166930b0e668e11a835be5bdc557e382e015ee431845e1cdcdce`.

On 2026-12-23, the offline browser suite passed in Chrome 159 on Linux at
1280 × 800 and 390 × 844, including mouse, keyboard and **emulated** touch
selection and reseeding, reduced motion, resizing and primer interaction.
No physical touchscreen or independent reviewer was available for this run.
Physical-device and classroom testing, independent review, and MG's scientific
and educator approval remain outstanding; these checks do not constitute release
approval.
