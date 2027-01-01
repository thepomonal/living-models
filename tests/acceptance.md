# Release review

1. Record the commit, artifact hash, source reference and requested changes. Confirm that the release is the file tested.
2. Run the [build and browser checks](../production/README.md). Investigate any failure or missing run. Extend the family checks when introducing new interactions. Current model-specific assertions cover the culture and rotating mechanisms.
3. Have a separate reviewer open the artifact offline, repeat its primary action by touch, pointer and keyboard, test resizing, reduced motion, focus, dismissal and sound, and check for clipping and developer copy. Record the reviewer, observations and any exceptions.
4. Ask the educator to verify the explanation, assumptions and scientific limits. Check third-party rights, privacy and attribution before release.
5. Record acceptance separately from automated results. A passing workflow does not grant publication approval.

## Interface change gate
For every new or revised model, apply the [interface change rules](../production/DESIGN-SYSTEM.md#interface-change-rules) and record the approved reference and any explicitly authorized exception.

- Opening and active states: compare every persistent control's presence, function, anchor and size against the reference. Verify no unsolicited header, label, start/collection button or presentation navigation on the experiential face. Check title recession, the information control, and the close control in their approved positions.
- Inspect every slide and modal at desktop 1280 × 800, touch/reduced-motion 390 × 844, and any additional supported viewport or presentation display. Require fully visible content and reachable actions, without internal scrollbars in either axis. Hidden/clipped excess content or unreachable focus targets fail, even without a visible scrollbar. Paginate or seek approved copy/layout revision; do not silently rewrite approved copy.
- Verify existing navigation, dismissal, focus restoration, mouse/touch/keyboard equivalence and explicit audio consent. Change only the requested model behavior; verify the protected shell and unaffected models do not drift.
- Where a criterion is not yet covered by the browser suite, record independent manual evidence; do not treat a static check or green workflow as proof of untested behavior. Extend checks for new control roles and interaction states before claiming coverage. New persistent controls or family changes require explicit design approval.
