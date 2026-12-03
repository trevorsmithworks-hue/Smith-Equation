/**
 * The Smith Equation — Sign-Preserving Exponentiation & Domain Toolkit
 * Author: Trevor Curtis Smith (2026)
 * License: MIT (Free for personal, academic, and commercial use)
 *
 * Formula: f_n(x) = x * (|x|^(n - 1)) = sgn(x) * |x|^n
 */

/**
 * Deterministic, NaN-safe signed power: f_n(x) = sgn(x) * |x|^n.
 * Preserves original sign direction across even and fractional powers.
 */
export function smithPower(
  x: number,
  n: number,
  minClamp = -1e12,
  maxClamp = 1e12
): number {
  if (Number.isNaN(x) || Number.isNaN(n) || x === 0) {
    return 0;
  }
  if (!Number.isFinite(x)) {
    return x < 0 ? minClamp : maxClamp;
  }

  const mag = Math.pow(Math.abs(x), n);
  if (!Number.isFinite(mag)) {
    return x < 0 ? minClamp : maxClamp;
  }

  const signedVal = Math.sign(x) * mag;
  return Math.min(maxClamp, Math.max(minClamp, signedVal));
}

/**
 * Game Controller / Robotics Thumbstick Response Curve.
 * Eliminates center-stick drift inside `deadzone` and smoothly scales
 * normalized deflection in [-1, 1] using the Smith Equation.
 */
export function controllerCurve(
  stickInput: number,
  deadzone = 0.08,
  exponent = 1.6
): number {
  if (Number.isNaN(stickInput)) return 0;

  const clamped = Math.min(1, Math.max(-1, stickInput));
  const dz = Math.min(0.95, Math.max(0, deadzone));
  const mag = Math.abs(clamped);

  if (mag <= dz) return 0;

  const normalized = (mag - dz) / (1 - dz);
  const curved = Math.pow(normalized, exponent);
  return Math.sign(clamped) * curved;
}

/**
 * Symmetric Audio DSP Soft-Clipper / Waveshaper.
 * Applies odd-harmonic saturation identically across positive and negative
 * waveform cycles without DC offset, normalized to [-1, 1].
 */
export function audioWaveshape(
  sample: number,
  drive = 2.0,
  exponent = 0.65
): number {
  if (Number.isNaN(sample) || sample === 0) return 0;

  const clamped = Math.min(1, Math.max(-1, sample));
  const safeDrive = Math.max(0.1, drive);
  const normFactor = Math.pow(safeDrive, exponent);

  const shaped = smithPower(
    clamped * safeDrive,
    exponent,
    -normFactor,
    normFactor
  );
  return shaped / normFactor;
}

/**
 * Bi-Directional Financial P&L Chart Scaling.
 * Scales positive gains and negative drawdowns on a single zero-centered axis.
 */
export function pnlChartScale(pnl: number, exponent = 0.5): number {
  return smithPower(pnl, exponent);
}

/**
 * Behavioral Finance / Prospect Theory Risk Utility Score.
 * Models asymmetric loss aversion (~2.0x downside sensitivity) safely.
 */
export function asymmetricRiskScore(
  pnl: number,
  alpha = 0.88,
  beta = 0.88,
  lossAversion = 2.0
): number {
  if (Number.isNaN(pnl) || pnl === 0) return 0;
  return pnl > 0
    ? smithPower(pnl, alpha)
    : lossAversion * smithPower(pnl, beta);
}

/**
 * Portfolio Drift / Sensor Jitter Deadband Filter.
 * Suppresses noise within [-threshold, +threshold] to 0.
 */
export function deadbandFilter(
  value: number,
  threshold: number,
  exponent = 1.0
): number {
  if (Number.isNaN(value) || Math.abs(value) <= Math.abs(threshold)) {
    return 0;
  }
  return smithPower(value, exponent);
}
