# Living Models production kit

See [assembly and verification](README.md) and [release review](../tests/acceptance.md).

## Authority
Morphogenesis: Git blob 2c11c463808ab6b54a140b366847b701837a4422, morphogenesis.html. Preserve the original. The study atlas derives from diesel-study-atlas-audio-refined.html, the MG review copy. Its SHA-256 is 7929f8df6a279de89d7dfd153a850df537c304a5e081e112ad4e3e2965b76038. The original mechanism, explanatory cards and soundtrack remain outside the kit.

The étude retains the pinned eight-second idle timer. Its title and primer come from Morphogenesis. The study template retains the Diesel atlas layout with component selection, manual stepping and a randomized quiz. It adds focus containment and uses the unit count for scoring. The shared core manages focus and optional audio consent.

## Protected scope
Title, typography, semantic interface colors, control geometry, navigation, dismissal, focus, reduced motion and audio consent. Rendering, scientific model, materials, choreography and music remain creative scope.

The Morphogenesis reference uses a bottom-left fitted editorial title, Arial/Helvetica weight 300, tracking -.045em, pointer transparency and interaction recession. Its information control is 48px, bottom-right, safe-area aware. Its primer has keyboard navigation, wheel navigation, Escape and backdrop dismissal, focus containment and restoration.

Do not conflate the existing Morphogenesis primer with later horizontal-card or Diesel study-aid variants. Extract those separately from approved source. The palette is not a restriction on scientific rendering colors.

## Interface change rules
These apply to new models and revisions. The approved shell is inherited, not recreated from memory. Changes to the phenomenon are not authorization to change the shell.

| If ... | Then ... |
| --- | --- |
| A new model is introduced | Select the approved experiential étude (Morphogenesis) or instructional study-aid (Diesel) family. Preserve the applicable interface, control roles, placement and behavior. A new family requires design approval. |
| A new button is requested | Reuse the approved control at its approved position when it has the same role. Prefer direct interaction with the phenomenon where appropriate, with keyboard and touch equivalents. If a genuinely new control is necessary, show its purpose, visibility, position and comparison to the approved shell for approval before making it persistent. Do not move or add other controls. |
| A new slide or explanatory card is requested | Add a fitted page inside the approved information deck or study-aid view. Use its existing navigation. Do not create deck arrows, counters, explanatory banners or presentation controls on the primary model face. |
| Slide or modal content does not fit | Paginate using the existing navigation or seek approved copy/layout revision. No scrollbars inside slides or modals. Do not hide overflow, clip content, or make controls unreachable to achieve apparent compliance. All content and actions must fit at supported viewports. |
| A new animation is requested | Animate the phenomenon or approved performance, not unrelated interface chrome. Preserve the approved title recession, dismissal and reduced-motion behavior. Add new playback controls only if required and approved under the button rule. |
| A new concept is introduced | Develop a distinct direct-working model or approved new deck page as appropriate; do not add unsolicited dashboards, explanatory banners, or panels to an existing model. Approved scientific and editorial copy remains unchanged unless revision is authorized. |
| Sound is introduced | Start silent. Use the approved user-gesture consent and reversible mute behavior. Do not add an arbitrary sound button or change an existing control location. Obtain approval of a new control placement if no approved slot exists. |
| A viewport or input mode changes | Fit the approved anchored layout and offer equivalent pointer, touch and keyboard actions without relocating settled controls or requiring scrolling within slides/modals. |
| An exception is proposed | Show the exact difference side by side with the approved reference and identify the reason, scope and QA before seeking explicit design approval. A model-specific exception does not change the shared family by default. |

### Experiential face and secondary views
The Morphogenesis face opens directly to the working full-bleed phenomenon, monumental fitted bottom-left editorial title and the single 48 px amber information control at bottom-right (16 px safe-area-aware inset). The title recedes on interaction and returns according to the pinned idle behavior. Information and slide navigation appear only on request; the close control occupies the approved corner. Do not add Begin, View Models, eyebrow labels, a persistent slide counter, or global pause/reset arrows to this face. A collection launcher or presentation deck is a separate interface, not a precedent for individual models. The Diesel study aid has its own approved instructional affordances; do not impose them on the experiential family.

### Review enforcement
For each candidate, inventory the visible controls and their purpose, state, anchor, dimensions, and accessible interaction. Compare opening, active, information-open and dismissed states with the selected pinned reference at the supported desktop and small/touch viewports (and the intended presentation display where applicable). Reject unapproved persistent controls, displaced anchors, extra chrome, clipped/unreachable content or any slide/modal scrollbar. Verify fitting with content boundaries and focus traversal, not merely hidden scrollbars. The existing static and browser checks are a floor: record a manual comparison for any criterion not yet implemented by the automated checks, and extend the family tests before claiming automated enforcement. A failed or missing required review is a blocker. A rule approval is not approval of a new template, educational model, published asset, or release.

## Gate
Static integrity, offline runtime, viewport layout, keyboard/pointer parity, modal behavior, audio consent and scientific review are required. Static checks alone cannot certify runtime behavior. Baseline changes require explicit approval. Do not alter current teaching-review artifacts.
