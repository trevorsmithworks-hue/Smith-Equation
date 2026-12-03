# The Smith Equation

**Sign-preserving, `NaN`-safe exponentiation and nonlinear scaling for deterministic software.**

[![Live Demo: Interactive Calculator](https://img.shields.io/badge/Live_Demo-Interactive_Calculator-38bdf8.svg)](https://trevorsmithworks-hue.github.io/Smith-Equation/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()
[![Languages](https://img.shields.io/badge/Languages-Python%20%7C%20TS%20%7C%20C%23%20%7C%20Rust%20%7C%20C%2B%2B-purple.svg)]()

$$f_n(x) = x \cdot \left(\vert{}x\vert{}^{n-1}\right) = \mathrm{sgn}(x) \cdot \vert{}x\vert{}^n$$

---

## Interactive Browser Calculator

Test any positive, negative, or fractional input directly in your browser with zero installation:

👉 **[Launch the Smith Equation Interactive Calculator](https://trevorsmithworks-hue.github.io/Smith-Equation/)** *(source in [`docs/index.html`](docs/index.html))*

* **Side-by-Side Live Comparison:** Evaluates $f_n(x)$ alongside standard `Math.pow(x, n)` in real time to highlight where standard exponentiation erases negative signs or crashes to `NaN`.
* **Step-by-Step Math Breakdown:** Displays both the **"No Negatives" Bracket Form** $x(\vert{}x\vert{}^{n-1})$ and the **Universal Form** $\mathrm{sgn}(x)\cdot\vert{}x\vert{}^n$ for every input.
* **One-Tap Domain Presets & Odd-Symmetry Graph:** Includes instant presets for WealthTech P&L scaling, audio waveshaping, controller curves, and aerodynamic drag plotted on a live interactive curve canvas.

---

## Visual Reference Sheets

| Core Formula & Examples | Standard Math vs. Smith Equation |
| :---: | :---: |
| ![The Smith Equation Overview](assets/IMG_1010.jpeg) | ![Standard vs Smith Comparison](assets/IMG_1011.jpeg) |

| The "No Negatives" Bracket Innovation | The Smith Equation in Computer Code |
| :---: | :---: |
| ![The No Negatives Bracket Innovation](assets/IMG_1015.jpeg) | ![The Smith Equation in Computer Code](assets/IMG_1016.jpeg) |

---

## Why Use the Smith Equation?

In standard arithmetic and floating-point math libraries (`Math.pow`, `std::pow`, `**`), raising negative inputs to even or fractional powers breaks directional symmetry or crashes pipelines:

| Operation ($x = -4$) | Standard Math / Code | The Smith Equation | Why It Matters in Software |
| :--- | :--- | :--- | :--- |
| **Square** ($n = 2$) | $(-4)^2 = +16$ *(sign lost)* | $-4 \times (\vert{}-4\vert{}) = -16$ | Preserves direction for losses, reverse thrust, and negative signals |
| **Cube** ($n = 3$) | $(-4)^3 = -64$ | $-4 \times (\vert{}-4\vert{}^2) = -64$ | Consistent behavior across odd and even integers alike |
| **Root** ($n = 0.5$) | `pow(-4, 0.5)` $\to$ `NaN` / $2i$ | $\mathrm{sgn}(-4) \cdot \vert{}-4\vert{}^{0.5} = -2$ | Eliminates `NaN` cascades and complex-number overhead on real inputs |
| **Zero** ($x = 0$) | `log(0)` $\to$ `-Infinity` | $f_n(0) = 0$ | Safe, continuous scaling right through zero crossings |

### The "No Negatives" Bracket Innovation
By keeping the original directional sign outside the bracket ($x$) and forcing all geometric multipliers inside the bracket to remain strictly non-negative ($\vert{}x\vert{}^{n-1}$), every power operation stays cleanly on the real number line ($\mathbb{R}$) and executes in deterministic $O(1)$ time via hardware sign-bit copying (`copysign`).

---

## Included Domain Presets

Every language module in this repository ships with **zero external dependencies**, built-in `NaN` / `±Infinity` guards, and ready-to-use presets:

1. **`smith_power(x, n, min_clamp, max_clamp)`** — Core sign-preserving exponentiation with circuit-breaker clamping.
2. **`controller_curve(input, deadzone, exponent)`** — Smooth analog thumbstick and robotics joystick response curve that eliminates center drift while preserving full `[-1, +1]` authority.
3. **`audio_waveshape(sample, drive, exponent)`** — Odd-symmetric soft saturation for audio DSP that adds warm harmonic compression across positive and negative cycles without DC offset.
4. **`pnl_chart_scale(pnl, exponent)`** — Bi-directional financial profit-and-loss scaling (`n = 0.5` default) for plotting small dividends alongside large positive or negative drawdowns on one zero-centered axis.
5. **`asymmetric_risk_score(pnl, alpha, beta, loss_aversion)`** — Behavioral finance / Prospect Theory risk utility ($x^\alpha$ for gains vs. $-\lambda\vert{}x\vert{}^\beta$ for losses).
6. **`deadband_filter(value, threshold, exponent)`** — Suppresses minor market whipsaws or sensor jitter inside `[-threshold, +threshold]` to zero.

---

## Quick Start Examples

### Python (`python/smith_equation.py`)
```python
from python.smith_equation import smith_power, controller_curve, pnl_chart_scale

print(smith_power(-4.0, 2.0))         # -16.0
print(smith_power(-4.0, 0.5))         # -2.0 (no NaN!)
print(controller_curve(-0.54, 0.08))  # Smooth, drift-free negative stick response
print(pnl_chart_scale(-25000.0))      # -158.11 (continuous bi-directional chart coordinate)
```

### TypeScript (`typescript/smithEquation.ts`)
```typescript
import { smithPower, audioWaveshape, asymmetricRiskScore } from "./typescript/smithEquation";

console.log(smithPower(-4, 0.5));             // -2
console.log(audioWaveshape(-0.6, 2.5, 0.65)); // Symmetric soft-clipped audio sample
console.log(asymmetricRiskScore(-10000));     // Prospect-weighted downside risk score
```

### C# (`csharp/SmithMath.cs`)
```csharp
using SmithEquation;

double root = SmithMath.SignedPower(-4.0, 0.5);           // -2.0
double chartY = SmithMath.PnlChartScale(-25000.0);        // -158.113883...
double filtered = SmithMath.DeadbandFilter(0.003, 0.005); // 0.0
```

### Rust (`rust/lib.rs`)
```rust
use smith_equation::{smith_power, pnl_chart_scale};

let root = smith_power(-4.0, 0.5, -1e12, 1e12); // -2.0
let chart_y = pnl_chart_scale(-25000.0, 0.5);   // -158.113883...
```

### C++ (`cpp/smith_equation.hpp`)
```cpp
#include "cpp/smith_equation.hpp"

double root = smith_equation::smith_power(-4.0, 0.5);       // -2.0
double stick = smith_equation::controller_curve(-0.54);     // Drift-free negative curve
```

---

## Attribution & License

Formulated and released free of charge by **Trevor Curtis Smith** (2026) under the [MIT License](LICENSE). Free to copy, modify, and use in open-source, academic, and commercial software systems.
