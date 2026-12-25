# Vibration fault detector

Classifies a fan as healthy, unbalanced or loose using an FFT.
Tested on simulated data only. Hardware testing is pending.

## How to run
    python -m pip install numpy
    python analysis/classify_fan.py

## Results (simulated, correct out of 100)

| Noise (g) | Healthy | Unbalanced | Loose |
|---|---|---|---|
| 0.02 | 100 | 100 | 100 |
| 0.1 | 97 | 100 | 100 |
| 0.2 | 30 | 68 | 100 |
| 0.4 | 0 | 2 | 100 |

## Limitations
At high noise, the program labels most fans as loose, so the
100 score for loose is misleading there. The vibration values
are assumed and not measured from a real fan.
## Speed detection (simulated unbalanced fan)
One trial per speed. Values are the detected speed in Hz.

| Noise (g) | 25 Hz | 40 Hz | 55 Hz |
|---|---|---|---|
| 0.02 | 24.8 | 39.8 | 55.0 |
| 0.1 | 24.8 | 39.7 | 55.1 |
| 0.2 | 24.7 | 39.7 | 55.2 |
| 0.4 | 24.6 | 39.4 | 55.4 |