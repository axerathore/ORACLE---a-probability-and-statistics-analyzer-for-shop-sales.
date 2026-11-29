import os
import random

import numpy as np
import pandas as pd
from scipy import stats
import pandas as pd

CSV_FILE_PATH = r"C:\Users\user\Desktop\probability and statistics analyzer for shop sales\Online Retail.xlsx"


def simulate_dice(rolls=1000):
    sample_space = [1, 2, 3, 4, 5, 6]
    count = 0
    for _ in range(rolls):
        if random.choice(sample_space) > 4:
            count += 1
    return count / rolls


def exact_probability(sample_space, event_rule):
    event = [x for x in sample_space if event_rule(x)]
    return len(event) / len(sample_space)


def phase1_probability_demo():
    print("\n=== PHASE 1: PROBABILITY DEMO ===")
    dice = [1, 2, 3, 4, 5, 6]
    print("Estimated P(roll > 4) from 1000 rolls:", simulate_dice(1000))
    p_greater = exact_probability(dice, lambda x: x > 4)
    print("Exact P(roll > 4):", round(p_greater, 4))
    print("Complement P(roll <= 4):", round(1 - p_greater, 4))
    print("Exact P(even):", round(exact_probability(dice, lambda x: x % 2 == 0), 4))


"""
ORACLE - a probability and statistics analyzer for shop sales.
Run with:  python oracle.py
Needs:     pip install numpy pandas scipy
"""

import os
import random

import numpy as np
import pandas as pd
from scipy import stats

CSV_FILE = "sales.csv"


# ---------- PHASE 1: PROBABILITY ----------

def simulate_dice(rolls=1000):
    sample_space = [1, 2, 3, 4, 5, 6]
    count = 0
    for _ in range(rolls):
        if random.choice(sample_space) > 4:
            count += 1
    return count / rolls


def exact_probability(sample_space, event_rule):
    favorable = [x for x in sample_space if event_rule(x)]
    return len(favorable) / len(sample_space)


def phase1_probability_demo():
    print("\n=== PHASE 1: PROBABILITY ===")
    dice = [1, 2, 3, 4, 5, 6]
    print("Estimated P(roll > 4) from 1000 rolls:", simulate_dice(1000))
    p_greater = exact_probability(dice, lambda x: x > 4)
    print("Exact P(roll > 4):", round(p_greater, 4))
    print("Complement P(roll <= 4):", round(1 - p_greater, 4))
    print("Exact P(even):", round(exact_probability(dice, lambda x: x % 2 == 0), 4))


# ---------- SAMPLE DATA (replace with real sales later) ----------

def make_sample_data():
    if os.path.exists(CSV_FILE):
        return
    rng = np.random.default_rng(42)
    dates = pd.date_range("2026-09-01", "2026-10-31", freq="D")
    units = []
    for d in dates:
        average = 20 if d.month == 9 else 23
        units.append(rng.poisson(average))
    df = pd.DataFrame({"date": dates, "units_sold": units})
    df["revenue"] = df["units_sold"] * 25
    df.to_csv(CSV_FILE, index=False)
    print("Created sample data file:", CSV_FILE)


# ---------- PHASE 2: DESCRIPTIVE STATISTICS ----------

def phase2_descriptive(df):
    print("\n=== PHASE 2: DESCRIPTIVE STATISTICS ===")
    units = df["units_sold"]
    print("Average daily units:", round(units.mean(), 2))
    print("Median:", units.median())
    print("Mode:", units.mode().iloc[0])
    print("Standard deviation:", round(units.std(), 2))
    print("25th and 75th percentile:", units.quantile(0.25), units.quantile(0.75))
    print("Skewness:", round(units.skew(), 2))
    print("Average daily revenue:", round(df["revenue"].mean(), 2))


# ---------- PHASE 3: PROBABILITY DISTRIBUTIONS ----------

def phase3_distributions(df):
    print("\n=== PHASE 3: DISTRIBUTIONS ===")
    avg = df["units_sold"].mean()
    print("P(exactly 20 units tomorrow):", round(stats.poisson.pmf(20, avg), 4))
    print("P(at least 25 units tomorrow):", round(1 - stats.poisson.cdf(24, avg), 4))


# ---------- PHASE 4: INFERENTIAL STATISTICS ----------

def phase4_inference(df):
    print("\n=== PHASE 4: INFERENTIAL STATISTICS ===")
    units = df["units_sold"]
    low, high = stats.t.interval(
        0.95, df=len(units) - 1, loc=units.mean(), scale=stats.sem(units)
    )
    print("95% confidence interval for average units:", round(low, 2), "to", round(high, 2))

    september = df[df["date"].dt.month == 9]["units_sold"]
    october = df[df["date"].dt.month == 10]["units_sold"]
    print("September average:", round(september.mean(), 2))
    print("October average:", round(october.mean(), 2))

    t_stat, p_value = stats.ttest_ind(october, september, equal_var=False)
    print("p-value:", round(p_value, 4))
    if p_value < 0.05:
        print("The difference is statistically significant.")
    else:
        print("The difference could be due to chance.")


# ---------- PHASE 5: RELATIONSHIPS AND TRENDS ----------

def phase5_relationships(df):
    print("\n=== PHASE 5: TRENDS AND RELATIONSHIPS ===")
    days = np.arange(len(df))
    result = stats.linregress(days, df["units_sold"])
    print("Trend slope (units per day):", round(result.slope, 4))
    print("Correlation with time (r):", round(result.rvalue, 3))
    if result.slope > 0:
        print("Sales are increasing over time.")
    else:
        print("Sales are decreasing over time.")


# ---------- MAIN ----------

def main():
    make_sample_data()
    df = pd.read_csv(CSV_FILE, parse_dates=["date"])
    print("Loaded", len(df), "days of sales from", CSV_FILE)

    phase1_probability_demo()
    phase2_descriptive(df)
    phase3_distributions(df)
    phase4_inference(df)
    phase5_relationships(df)


if __name__ == "__main__":
    main()