// The Smith Equation — Sign-Preserving Exponentiation & Domain Toolkit
// Author: Trevor Curtis Smith (2026)
// License: MIT (Free for personal, academic, and commercial use)
// Formula: f_n(x) = x * (|x|^(n - 1)) = sgn(x) * |x|^n

#pragma once

#include <algorithm>
#include <cmath>

namespace smith_equation {

/// Deterministic, NaN-safe signed power: f_n(x) = sgn(x) * |x|^n.
inline double smith_power(
    double x,
    double n,
    double min_clamp = -1e12,
    double max_clamp = 1e12) noexcept
{
    if (std::isnan(x) || std::isnan(n) || x == 0.0) {
        return 0.0;
    }
    if (std::isinf(x)) {
        return x < 0.0 ? min_clamp : max_clamp;
    }

    const double mag = std::pow(std::abs(x), n);
    if (std::isinf(mag)) {
        return x < 0.0 ? min_clamp : max_clamp;
    }

    const double signed_val = std::copysign(mag, x);
    return std::clamp(signed_val, min_clamp, max_clamp);
}

/// Game Controller / Robotics Thumbstick Response Curve in [-1.0, 1.0].
inline double controller_curve(
    double stick_input,
    double deadzone = 0.08,
    double exponent = 1.6) noexcept
{
    if (std::isnan(stick_input)) {
        return 0.0;
    }

    const double clamped = std::clamp(stick_input, -1.0, 1.0);
    const double dz = std::clamp(deadzone, 0.0, 0.95);
    const double mag = std::abs(clamped);

    if (mag <= dz) {
        return 0.0;
    }

    const double normalized = (mag - dz) / (1.0 - dz);
    const double curved = std::pow(normalized, exponent);
    return std::copysign(curved, clamped);
}

/// Symmetric Audio DSP Soft-Clipper / Waveshaper normalized to [-1.0, 1.0].
inline double audio_waveshape(
    double sample,
    double drive = 2.0,
    double exponent = 0.65) noexcept
{
    if (std::isnan(sample) || sample == 0.0) {
        return 0.0;
    }

    const double clamped = std::clamp(sample, -1.0, 1.0);
    const double safe_drive = std::max(0.1, drive);
    const double norm_factor = std::pow(safe_drive, exponent);

    const double shaped = smith_power(clamped * safe_drive, exponent, -norm_factor, norm_factor);
    return shaped / norm_factor;
}

/// Bi-Directional Financial P&L Chart Scaling (default n = 0.5).
inline double pnl_chart_scale(double pnl, double exponent = 0.5) noexcept
{
    return smith_power(pnl, exponent);
}

/// Behavioral Finance / Prospect Theory Risk Utility Score.
inline double asymmetric_risk_score(
    double pnl,
    double alpha = 0.88,
    double beta = 0.88,
    double loss_aversion = 2.0) noexcept
{
    if (std::isnan(pnl) || pnl == 0.0) {
        return 0.0;
    }
    return pnl > 0.0
        ? smith_power(pnl, alpha)
        : loss_aversion * smith_power(pnl, beta);
}

/// Portfolio Drift / Sensor Jitter Deadband Filter.
inline double deadband_filter(
    double value,
    double threshold,
    double exponent = 1.0) noexcept
{
    if (std::isnan(value) || std::abs(value) <= std::abs(threshold)) {
        return 0.0;
    }
    return smith_power(value, exponent);
}

} // namespace smith_equation
