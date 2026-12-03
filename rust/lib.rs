//! The Smith Equation — Sign-Preserving Exponentiation & Domain Toolkit
//! Author: Trevor Curtis Smith (2026)
//! License: MIT (Free for personal, academic, and commercial use)
//!
//! Formula: f_n(x) = x * (|x|^(n - 1)) = sgn(x) * |x|^n

/// Deterministic, NaN-safe signed power: f_n(x) = sgn(x) * |x|^n.
#[inline]
pub fn smith_power(x: f64, n: f64, min_clamp: f64, max_clamp: f64) -> f64 {
    if x.is_nan() || n.is_nan() || x == 0.0 {
        return 0.0;
    }
    if x.is_infinite() {
        return if x.is_sign_negative() { min_clamp } else { max_clamp };
    }

    let mag = x.abs().powf(n);
    if mag.is_infinite() {
        return if x.is_sign_negative() { min_clamp } else { max_clamp };
    }

    mag.copysign(x).clamp(min_clamp, max_clamp)
}

/// Game Controller / Robotics Thumbstick Response Curve in [-1.0, 1.0].
#[inline]
pub fn controller_curve(stick_input: f64, deadzone: f64, exponent: f64) -> f64 {
    if stick_input.is_nan() {
        return 0.0;
    }

    let clamped = stick_input.clamp(-1.0, 1.0);
    let dz = deadzone.clamp(0.0, 0.95);
    let mag = clamped.abs();

    if mag <= dz {
        return 0.0;
    }

    let normalized = (mag - dz) / (1.0 - dz);
    normalized.powf(exponent).copysign(clamped)
}

/// Symmetric Audio DSP Soft-Clipper / Waveshaper normalized to [-1.0, 1.0].
#[inline]
pub fn audio_waveshape(sample: f64, drive: f64, exponent: f64) -> f64 {
    if sample.is_nan() || sample == 0.0 {
        return 0.0;
    }

    let clamped = sample.clamp(-1.0, 1.0);
    let safe_drive = drive.max(0.1);
    let norm_factor = safe_drive.powf(exponent);

    let shaped = smith_power(clamped * safe_drive, exponent, -norm_factor, norm_factor);
    shaped / norm_factor
}

/// Bi-Directional Financial P&L Chart Scaling (e.g., exponent = 0.5).
#[inline]
pub fn pnl_chart_scale(pnl: f64, exponent: f64) -> f64 {
    smith_power(pnl, exponent, -1e12, 1e12)
}

/// Behavioral Finance / Prospect Theory Risk Utility Score.
#[inline]
pub fn asymmetric_risk_score(pnl: f64, alpha: f64, beta: f64, loss_aversion: f64) -> f64 {
    if pnl.is_nan() || pnl == 0.0 {
        return 0.0;
    }
    if pnl > 0.0 {
        smith_power(pnl, alpha, -1e12, 1e12)
    } else {
        loss_aversion * smith_power(pnl, beta, -1e12, 1e12)
    }
}

/// Portfolio Drift / Sensor Jitter Deadband Filter.
#[inline]
pub fn deadband_filter(value: f64, threshold: f64, exponent: f64) -> f64 {
    if value.is_nan() || value.abs() <= threshold.abs() {
        return 0.0;
    }
    smith_power(value, exponent, -1e12, 1e12)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_smith_power_core() {
        assert_eq!(smith_power(-4.0, 2.0, -1e12, 1e12), -16.0);
        assert_eq!(smith_power(-4.0, 3.0, -1e12, 1e12), -64.0);
        assert_eq!(smith_power(-4.0, 0.5, -1e12, 1e12), -2.0);
        assert_eq!(smith_power(f64::NAN, 0.5, -1e12, 1e12), 0.0);
    }

    #[test]
    fn test_presets() {
        assert_eq!(controller_curve(0.05, 0.08, 1.6), 0.0);
        assert!((controller_curve(-1.0, 0.08, 1.6) - (-1.0)).abs() < 1e-12);
        assert!((audio_waveshape(-1.0, 2.0, 0.65) - (-1.0)).abs() < 1e-12);
        assert_eq!(pnl_chart_scale(-100.0, 0.5), -10.0);
        assert_eq!(deadband_filter(0.003, 0.005, 1.0), 0.0);
    }
}
