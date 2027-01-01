# Living Models — Production Discipline

Approved implementations constitute the authoritative design system. Inspect the applicable pinned reference before implementation. Preserve approved elements outside the requested scope. Reuse protected components; do not reconstruct them from memory.

Do not introduce unsolicited chrome, labels, borders, panels, sliders, branding or editorial content. Distributed models must remain standalone offline HTML. Development tooling must not become a runtime dependency.

Run applicable static and browser regression checks before human review. Correct failures first. Missing verification is a blocker, not a pass. Never invent reviewer approval. Human review concerns scientific, pedagogical and artistic judgment.

Implementer, reviewer and convergence responsibilities are distinct. The convergence role rejects builds with failed or missing required evidence. Conflicts with approved references require explicit resolution.

Read production/DESIGN-SYSTEM.md and production/README.md. Run python3 tests/browser-checks.py and follow tests/acceptance.md. Keep approved artifacts pinned and unchanged. Record missing independent or educator review explicitly.

Apply the if/then interface-change rules in production/DESIGN-SYSTEM.md before adding buttons, slides, modals, animation, sound, or concepts. Never introduce scrollbars inside slides or modals. Paginate or seek approved copy/layout revision if content does not fit; clipping and unreachable content are failures. Compare the actual visible control set and geometry against the approved family before review.
