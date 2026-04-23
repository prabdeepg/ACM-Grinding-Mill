#!/usr/bin/env python3
"""
Tolerance Stack-Up Analyzer for ACM Critical Dimensions
Performs worst-case (WC) and root-sum-square (RSS) analysis.
"""

import numpy as np
from dataclasses import dataclass
from typing import List
import json


@dataclass
class DimensionContributor:
    name: str
    nominal: float       # mm
    tolerance: float     # ±mm (bilateral symmetric)
    direction: int       # +1 if positive gap contribution, -1 if negative
    distribution: str    # "uniform", "normal", "bilateral"


class ToleranceStackAnalyzer:
    def __init__(self, gap_nominal: float):
        self.gap_nominal = gap_nominal
        self.contributors: List[DimensionContributor] = []

    def add(self, name: str, nominal: float, tolerance: float, direction: int = 1, distribution: str = "bilateral"):
        self.contributors.append(DimensionContributor(name, nominal, tolerance, direction, distribution))
        return self  # Enable chaining

    def worst_case(self) -> dict:
        """Calculate worst-case (WC) gap limits."""
        gap_max = self.gap_nominal + sum(c.tolerance for c in self.contributors)
        gap_min = self.gap_nominal - sum(c.tolerance for c in self.contributors)
        return {
            "method": "Worst Case",
            "gap_nominal": self.gap_nominal,
            "gap_max": round(gap_max, 4),
            "gap_min": round(gap_min, 4),
            "total_tolerance": round(gap_max - gap_min, 4),
        }

    def rss(self, sigma: float = 3.0) -> dict:
        """Calculate RSS (statistical) gap limits at given sigma level."""
        rss_tol = np.sqrt(sum(c.tolerance**2 for c in self.contributors))
        gap_max = self.gap_nominal + rss_tol
        gap_min = self.gap_nominal - rss_tol
        return {
            "method": f"RSS ({sigma}σ = {sigma/3*100:.0f}% confidence)",
            "gap_nominal": self.gap_nominal,
            "gap_max": round(gap_max, 4),
            "gap_min": round(gap_min, 4),
            "rss_tolerance": round(rss_tol, 4),
        }

    def monte_carlo(self, n_samples: int = 100000) -> dict:
        """Monte Carlo simulation of gap distribution."""
        gap_samples = np.zeros(n_samples)

        for c in self.contributors:
            if c.distribution == "uniform":
                samples = np.random.uniform(-c.tolerance, c.tolerance, n_samples)
            else:  # normal (3σ = tolerance)
                samples = np.random.normal(0, c.tolerance / 3, n_samples)
                samples = np.clip(samples, -c.tolerance, c.tolerance)
            gap_samples += c.direction * samples

        gap_samples += self.gap_nominal

        return {
            "method": "Monte Carlo",
            "n_samples": n_samples,
            "gap_mean": round(float(np.mean(gap_samples)), 4),
            "gap_std": round(float(np.std(gap_samples)), 4),
            "gap_min_1pct": round(float(np.percentile(gap_samples, 1)), 4),
            "gap_max_99pct": round(float(np.percentile(gap_samples, 99)), 4),
            "gap_min_0_1pct": round(float(np.percentile(gap_samples, 0.1)), 4),
            "gap_max_99_9pct": round(float(np.percentile(gap_samples, 99.9)), 4),
        }

    def report(self):
        """Print full analysis report."""
        print("=" * 60)
        print("TOLERANCE STACK-UP ANALYSIS REPORT")
        print("=" * 60)
        print(f"Gap nominal: {self.gap_nominal}mm\n")

        print("Contributors:")
        print(f"  {'Name':<30} {'Nominal':>10} {'Tol (±)':>10} {'Dir':>5}")
        print("  " + "-" * 55)
        for c in self.contributors:
            sign = "+" if c.direction > 0 else "-"
            print(f"  {c.name:<30} {c.nominal:>10.3f} {c.tolerance:>10.4f} {sign:>5}")

        print()
        wc = self.worst_case()
        print(f"Worst Case:  {wc['gap_min']:.4f} to {wc['gap_max']:.4f}mm  (range ±{wc['total_tolerance']/2:.4f}mm)")

        rss3 = self.rss(3.0)
        print(f"RSS (3σ):    {rss3['gap_min']:.4f} to {rss3['gap_max']:.4f}mm  (±{rss3['rss_tolerance']:.4f}mm)")

        mc = self.monte_carlo()
        print(f"Monte Carlo: mean={mc['gap_mean']:.4f}mm, σ={mc['gap_std']:.4f}mm")
        print(f"             99.8% range: {mc['gap_min_0_1pct']:.4f} to {mc['gap_max_99_9pct']:.4f}mm")
        print()


if __name__ == "__main__":
    # ACM Classifier Gap Stack-Up
    print("\nACM Classifier Blade Clearance Stack-Up\n")
    analyzer = ToleranceStackAnalyzer(gap_nominal=0.80)
    analyzer.add("Housing bore depth", 240.00, 0.050, +1)
    analyzer.add("Classifier shaft shoulder", 48.00, 0.020, -1)
    analyzer.add("Shim stack (custom)", 191.20, 0.005, -1)
    analyzer.add("Blade hub depth", 0.00, 0.010, +1)
    analyzer.report()

    # Rotor shaft journal stack-up
    print("\nRotor Bore-Shaft Fit Analysis (H7/p6 at ⌀50mm)\n")
    fit = ToleranceStackAnalyzer(gap_nominal=-0.034)  # Negative = interference
    fit.add("Shaft OD (p6)", 50.000, 0.008, +1)
    fit.add("Bore ID (H7)", 50.000, 0.012, -1)
    fit.report()
