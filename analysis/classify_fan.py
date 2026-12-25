import numpy as np

FS, N = 500, 128          # samples per second, samples per test
NOISE = 0.02            # sensor noise in g
DF = FS / N               # frequency step of the FFT
rng = np.random.default_rng(1)
t = np.arange(N) / FS
window = np.hanning(N)

# vibration at 1x, 2x and 3x fan speed (assumed values)
CASES = {
    "Healthy":    (0.05, 0.00, 0.00),
    "Unbalanced": (0.40, 0.00, 0.00),
    "Loose":      (0.20, 0.12, 0.07),
}

def make_signal(speed, amps):
    x = 1 + rng.normal(0, NOISE, N)
    for k, a in enumerate(amps, start=1):
        x += a * np.sin(2 * np.pi * k * speed * t + rng.uniform(0, 2 * np.pi))
    return x

def classify(x):
    spec = 2 * np.abs(np.fft.rfft((x - x.mean()) * window)) / window.sum()

    # fan speed = strongest peak above 10 Hz
    start = int(10 / DF) + 1
    end = int(70 / DF) + 1
    p = start + spec[start:end].argmax()
    a, b, c = spec[p-1], spec[p], spec[p+1]
    offset = np.clip(0.5 * (a - c) / (a - 2*b + c), -0.5, 0.5)
    speed = (p + offset) * DF
    classify.speed = speed
    def level(f):
        i = round(f / DF)
        return spec[i-1:i+2].max()

    one = level(speed)
    harmonics = level(2 * speed) + level(3 * speed)

    if harmonics > 0.08 and harmonics > 0.3 * one:
        return "Loose"
    if one > 0.15:
        return "Unbalanced"
    return "Healthy"

for name, amps in CASES.items():
    correct = 0
    for _ in range(100):
        speed = rng.uniform(20, 60)
        correct += classify(make_signal(speed, amps)) == name
    print(f"{name}: {correct}/100 correct")
for true_speed in (25, 40, 55):
    classify(make_signal(true_speed, CASES["Unbalanced"]))
    print(f"True speed {true_speed} Hz, found {classify.speed:.1f} Hz")