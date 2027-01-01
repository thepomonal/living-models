# Approved placeholder template examples

These content-free examples exercise the existing protected production families. They are development fixtures, not educational content or released models. The assembly kit supplies the interface; examples supply mock phenomena and placeholder copy only.

From repository root, build each to an unused local path:

```sh
python3 production/build.py production/examples/etude test-results/Etude.html
python3 production/build.py production/examples/study-aid test-results/Study.html
python3 production/verify.py test-results/Etude.html test-results/Study.html
python3 tests/template-checks.py
```

The approved initial assembled files have SHA-256:
- Étude: `911b33db29b615e205b991337844d3a82ad739d1ba3376614b3f223708ef4074`
- Study aid: `14cbe880d88417e1ac792a66af1e6c22b07f83346b7a5f38651994274b1fb506`

Keep the two families independent. An approved modification to their shared shell or fixture content requires a new comparison, explicit design approval, a deliberate fingerprint update and regression evidence. Do not place placeholder outputs in the published model collection.
