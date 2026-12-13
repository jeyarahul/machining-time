# Machining time estimator

Compare drilling with multi-pass turning at fixed spindle speed. Python 3, standard library only.

```sh
python machining.py
python machining.py --diameter 50 --final 42 --depth 1.5 --length 120 --speed 60 --feed 0.2
```

The default 25 mm drill travels 100 mm in 1.496 minutes at 190.99 RPM. The turning example takes three passes because the radial allowance is 4 mm.

Use mm for diameters, radial depth and travel, m/min for cutting speed and mm/rev for feed. RPM = 1000 × speed / (π × starting diameter). Cutting minutes = passes × travel / (RPM × feed). Include approach in travel if needed. Excludes setup, tool changes, pecking and return strokes.

[Interactive workbench](https://jeyarahul.github.io/mechlab/)