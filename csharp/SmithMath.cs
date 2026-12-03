// The Smith Equation — Sign-Preserving Exponentiation & Domain Toolkit
// Author: Trevor Curtis Smith (2026)
// License: MIT (Free for personal, academic, and commercial use)
// Formula: f_n(x) = x * (|x|^(n - 1)) = sgn(x) * |x|^n

using System;

namespace SmithEquation
{
    public static class SmithMath
    {
        /// <summary>
        /// Deterministic, NaN-safe signed power: f_n(x) = sgn(x) * |x|^n.
        /// Preserves original sign direction across even and fractional powers.
        /// </summary>
        public static double SignedPower(
            double x,
            double n,
            double minClamp = -1e12,
            double maxClamp = 1e12)
        {
            if (double.IsNaN(x) || double.IsNaN(n) || x == 0.0)
                return 0.0;

            if (double.IsInfinity(x))
                return x < 0.0 ? minClamp : maxClamp;

            double mag = Math.Pow(Math.Abs(x), n);
            if (double.IsInfinity(mag))
                return x < 0.0 ? minClamp : maxClamp;

            double signedVal = Math.CopySign(mag, x);
            return Math.Clamp(signedVal, minClamp, maxClamp);
        }

        /// <summary>
        /// Game Controller / Robotics Thumbstick Response Curve.
        /// Removes center drift within deadzone and smoothly maps [-1, 1].
        /// </summary>
        public static double ControllerCurve(
            double stickInput,
            double deadzone = 0.08,
            double exponent = 1.6)
        {
            if (double.IsNaN(stickInput))
                return 0.0;

            double clamped = Math.Clamp(stickInput, -1.0, 1.0);
            double dz = Math.Clamp(deadzone, 0.0, 0.95);
            double mag = Math.Abs(clamped);

            if (mag <= dz)
                return 0.0;

            double normalized = (mag - dz) / (1.0 - dz);
            double curved = Math.Pow(normalized, exponent);
            return Math.CopySign(curved, clamped);
        }

        /// <summary>
        /// Symmetric Audio DSP Soft-Clipper / Waveshaper normalized to [-1, 1].
        /// </summary>
        public static double AudioWaveshape(
            double sample,
            double drive = 2.0,
            double exponent = 0.65)
        {
            if (double.IsNaN(sample) || sample == 0.0)
                return 0.0;

            double clamped = Math.Clamp(sample, -1.0, 1.0);
            double safeDrive = Math.Max(0.1, drive);
            double normFactor = Math.Pow(safeDrive, exponent);

            double shaped = SignedPower(clamped * safeDrive, exponent, -normFactor, normFactor);
            return shaped / normFactor;
        }

        /// <summary>
        /// Bi-Directional Financial P&L Chart Scaling (default n = 0.5).
        /// </summary>
        public static double PnlChartScale(double pnl, double exponent = 0.5)
        {
            return SignedPower(pnl, exponent);
        }

        /// <summary>
        /// Behavioral Finance / Prospect Theory Risk Utility Score.
        /// </summary>
        public static double AsymmetricRiskScore(
            double pnl,
            double alpha = 0.88,
            double beta = 0.88,
            double lossAversion = 2.0)
        {
            if (double.IsNaN(pnl) || pnl == 0.0)
                return 0.0;

            return pnl > 0.0
                ? SignedPower(pnl, alpha)
                : lossAversion * SignedPower(pnl, beta);
        }

        /// <summary>
        /// Portfolio Drift / Sensor Jitter Deadband Filter.
        /// </summary>
        public static double DeadbandFilter(
            double value,
            double threshold,
            double exponent = 1.0)
        {
            if (double.IsNaN(value) || Math.Abs(value) <= Math.Abs(threshold))
                return 0.0;

            return SignedPower(value, exponent);
        }
    }
}
