# Building Living Models

Python 3.12 assembles trusted sources. Students need only the resulting HTML file.
Run from the repository root and choose an unused destination. The builder refuses to overwrite files.

```sh
python3 production/build.py morphogenesis test-results/culture.html
python3 production/build.py tests/wheel test-results/wheel.html
python3 production/verify.py test-results/*.html
```

The first command extracts the simulation and six cards from the pinned original. The second builds a three-part study aid that exercises the atlas, operation controls and quiz. The wheel includes a silent audio context for consent testing.

## Authoring

Make a folder with model.json and model.js. Only use trusted local code and markup. Keep assembled releases in the repository root. The templates embed the tokens and interaction core on every build.

An étude needs this shape of model.json.

```json
{
  "family": "etude",
  "title": "Ripples",
  "instructions": "Tap the water or press Space to start a wave.",
  "slides": [["Disturb the surface", "Watch the crest move away from its source."]]
}
```

The script receives canvas and live (the status element). Draw immediately. Provide pointer and keyboard equivalents. Keep the model code inside its own closure to avoid conflicting with primer bindings.

For a study aid, copy tests/wheel. Supply exhibit.html with a scene element, a model.js defining angle a, increment, running, draw(), setRun(value) and targets in unit order. Each unit has a name, explanation, label and inspection angle. Supply style.css and extensions.js as needed. Wire accessible hotspots in extensions.js after atlas initialization. For sound, bindSound(button, enable, mute) defers initialization to a user gesture. Remove the silent fixture for a silent product.

## Verification

```sh
python3 -m venv .venv
.venv/bin/python -m pip install playwright==1.51.0
.venv/bin/python -m playwright install chromium
.venv/bin/python tests/browser-checks.py
```

Set CHROMIUM to a local Chromium executable to use an existing installation. Add --diesel followed by the original review file path to check that private reference. The public workflow runs without it. Both builds run offline at 1280 × 800 and 390 × 844. The phone case emulates touch and reduced motion. See [acceptance](../tests/acceptance.md) before distributing a model.

For the approved content-free experiential and study-aid template input examples, see [examples](examples/README.md). These are development fixtures only. Run `python3 tests/template-checks.py` to verify their exact assembled artifacts and interface behavior on the supported test viewports.
