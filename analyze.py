# analyze.py
# SUMMARY: Cars break down when they have gone long since their last service (correlation +0.40
# with breakdown) and when they are driven hard every day (avg_daily_km +0.25; load_factor +0.22
# says the same thing, the two move together at 0.88). Total mileage and age do NOT matter
# (correlation 0.00 for both: breakdown cars average 53,448 km / 5.9 years, the others 53,302 km / 5.9).
#
# Risk score: 0-100, the weighted average of each car's percentile rank on km_since_service and
# avg_daily_km, with weights proportional to how strongly each column tracks breakdowns.

import pandas as pd

FACTORS = ["km_since_service", "avg_daily_km"]


def main() -> None:
    """Show which columns separate the broken-down cars, then print the cars ranked by risk."""
    df = pd.read_csv("fleet_history.csv")

    print("Average per column, cars that did not break down (0) vs did (1):")
    columns = ["odometer_km", "age_years", "km_since_service", "avg_daily_km", "load_factor"]
    print(df.groupby("broke_down")[columns].mean().round(2).T)
    correlation = df[columns + ["broke_down"]].corr()["broke_down"].drop("broke_down")
    print("\nCorrelation with breakdown:")
    print(correlation.round(3))

    weights = correlation[FACTORS] / correlation[FACTORS].sum()
    df["risk_score"] = 100 * sum(df[col].rank(pct=True) * w for col, w in weights.items())

    print("\nWeights:", {col: round(w, 2) for col, w in weights.items()})
    print("Average risk score, no breakdown vs breakdown:")
    print(df.groupby("broke_down")["risk_score"].mean().round(1))
    top = df.nlargest(len(df) // 4, "risk_score")
    print(f"Of the {len(top)} highest-risk cars, {top['broke_down'].mean():.0%} broke down "
          f"(whole fleet: {df['broke_down'].mean():.0%}).")

    print("\nCars ranked by risk, highest first:")
    ranked = df.sort_values("risk_score", ascending=False)
    print(ranked[["car_id", "risk_score", "km_since_service", "avg_daily_km", "broke_down"]]
          .round({"risk_score": 1}).to_string(index=False))


if __name__ == "__main__":
    main()
