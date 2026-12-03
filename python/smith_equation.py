"""
The Smith Equation — Sign-Preserving Exponentiation & Domain Toolkit
Author: Trevor Curtis Smith (2026)
License: MIT (Free for personal, academic, and commercial use)

Formula: f_n(x) = x * (|x|^(n - 1)) = sgn(x) * |x|^n
"""

import math


def smith_power(
    x: float,
    n: float,
    min_clamp: float = -1e12,
    max_clamp: float = 1e12,
) -> float:
    """
    Deterministic, NaN-safe signed power: f_n(x) = sgn(x) * |x|^n.
    Preserves original sign direction across even and fractional powers.
    """
    if math.isnan(x) or math.isnan(n) or x == 0.0:
        return 0.0
    if math.isinf(x):
        return min_clamp if x < 0.0 else max_clamp

    mag = math.pow(abs(x), n)
    if math.isinf(mag):
        return min_clamp if x < 0.0 else max_clamp

    signed_val = math.copysign(mag, x)
    return max(min_clamp, min(max_clamp, signed_val))


def controller_curve(
    stick_input: float,
    deadzone: float = 0.08,
    exponent: float = 1.6,
) -> float:
    """
    Game Controller / Robotics Thumbstick Response Curve.
    Eliminates center-stick drift inside `deadzone`, smoothly ramps from 0.0
    at the deadzone edge to +-1.0 at full deflection, and preserves sign.
    """
    if math.isnan(stick_input):
        return 0.0

    clamped = max(-1.0, min(1.0, stick_input))
    dz = max(0.0, min(0.95, deadzone))
    mag = abs(clamped)

    if mag <= dz:
        return 0.0

    normalized = (mag - dz) / (1.0 - dz)
    curved = math.pow(normalized, exponent)
    return math.copysign(curved, clamped)


def audio_waveshape(
    sample: float,
    drive: float = 2.0,
    exponent: float = 0.65,
) -> float:
    """
    Symmetric Audio DSP Soft-Clipper / Waveshaper.
    Applies odd-harmonic compression identically to positive and negative
    waveform cycles without introducing DC offset, normalized to [-1.0, 1.0].
    """
    if math.isnan(sample) or sample == 0.0:
        return 0.0

    clamped = max(-1.0, min(1.0, sample))
    safe_drive = max(0.1, drive)
    norm_factor = math.pow(safe_drive, exponent)

    shaped = smith_power(clamped * safe_drive, exponent, -norm_factor, norm_factor)
    return shaped / norm_factor


def pnl_chart_scale(pnl: float, exponent: float = 0.5) -> float:
    """
    Bi-Directional Financial P&L Chart Scaling.
    Compresses large gains and losses onto a single continuous zero-centered
    visual axis where standard log(x) charts fail on negative returns.
    """
    return smith_power(pnl, exponent)


def asymmetric_risk_score(
    pnl: float,
    alpha: float = 0.88,
    beta: float = 0.88,
    loss_aversion: float = 2.0,
) -> float:
    """
    Behavioral Finance / Prospect Theory Risk Utility Score.
    Models investor loss sensitivity (losses weighted by `loss_aversion`, ~2.0x)
    while preserving directional sign and diminishing marginal sensitivity.
    """
    if math.isnan(pnl) or pnl == 0.0:
        return 0.0
    if pnl > 0.0:
        return smith_power(pnl, alpha)
    return loss_aversion * smith_power(pnl, beta)


def deadband_filter(
    value: float,
    threshold: float,
    exponent: float = 1.0,
) -> float:
    """
    Portfolio Drift / Sensor Jitter Deadband Filter.
    Suppresses minor fluctuations within [-threshold, +threshold] to 0.0,
    and applies signed power scaling outside the band.
    """
    if math.isnan(value) or abs(value) <= abs(threshold):
        return 0.0
    return smith_power(value, exponent)


if __name__ == "__main__":
    # Built-in verification tests
    assert smith_power(-4.0, 2.0) == -16.0
    assert smith_power(-4.0, 3.0) == -64.0
    assert smith_power(-4.0, 0.5) == -2.0
    assert smith_power(float("nan"), 0.5) == 0.0
    assert controller_curve(0.05, deadzone=0.08) == 0.0
    assert math.isclose(controller_curve(-1.0, deadzone=0.08), -1.0)
    assert math.isclose(audio_waveshape(-1.0, drive=2.5, exponent=0.65), -1.0)
    assert pnl_chart_scale(-100.0, 0.5) == -10.0
    assert asymmetric_risk_score(-100.0, 1.0, 1.0, 2.0) == -200.0
    assert deadband_filter(0.004, threshold=0.005) == 0.0
    print("All Smith Equation Python checks passed successfully!")
