# ==========================================================
# Manufacturing Production Data Analysis
# Uses SYNTHETIC (made-up) data - not real company data.
# ==========================================================

import os                              # to build file paths that work on any computer
import pandas as pd                    # for working with tables of data
import matplotlib.pyplot as plt        # for drawing charts

# ----------------------------------------------------------
# STEP 0: Set up file paths
# ----------------------------------------------------------
# Folder where this script lives (the "analysis" folder)
script_folder = os.path.dirname(os.path.abspath(__file__))
# Project root = one folder above "analysis"
project_folder = os.path.dirname(script_folder)

data_file = os.path.join(project_folder, "data", "production_data.csv")
chart_folder = os.path.join(project_folder, "visualizations")

# Create the charts folder if it does not exist
os.makedirs(chart_folder, exist_ok=True)

# ----------------------------------------------------------
# STEP 1: Load the data
# ----------------------------------------------------------
df = pd.read_csv(data_file)

# ----------------------------------------------------------
# STEP 2: Data inspection
# ----------------------------------------------------------
print("=" * 60)
print("STEP 2: DATA INSPECTION")
print("=" * 60)
print("Shape (rows, columns):", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nColumn data types:")
print(df.dtypes)
print("\nMissing values per column:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nSummary statistics:")
print(df.describe())

# ----------------------------------------------------------
# STEP 3: Basic data cleaning
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 3: DATA CLEANING")
print("=" * 60)

rows_before = len(df)

# Convert the Date column from text to real dates
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicate rows and rows with missing values
df = df.drop_duplicates()
df = df.dropna()

# Remove extra spaces in text columns
for col in ["Product", "Machine", "Shift"]:
    df[col] = df[col].str.strip()

print("Rows before cleaning:", rows_before)
print("Rows after cleaning :", len(df))

# ----------------------------------------------------------
# STEP 4: Data validation
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 4: DATA VALIDATION")
print("=" * 60)

# Check 1: Units_Produced must be greater than zero
bad_produced = (df["Units_Produced"] <= 0).sum()
print("Rows with Units_Produced <= 0           :", bad_produced)

# Check 2: Passed + Failed must equal Produced
bad_total = (df["Units_Passed"] + df["Units_Failed"] != df["Units_Produced"]).sum()
print("Rows where Passed + Failed != Produced  :", bad_total)

# Check 3: No negative values anywhere
negatives = (df[["Units_Produced", "Units_Passed", "Units_Failed"]] < 0).sum().sum()
print("Negative values found                   :", negatives)

# Keep only valid rows (this removes nothing if the data is already clean)
df = df[(df["Units_Produced"] > 0) &
        (df["Units_Passed"] + df["Units_Failed"] == df["Units_Produced"])]

if bad_produced == 0 and bad_total == 0 and negatives == 0:
    print("Validation PASSED: all rows are valid.")

# ----------------------------------------------------------
# STEP 5: Overall KPIs (Key Performance Indicators)
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 5: OVERALL PRODUCTION SUMMARY")
print("=" * 60)

total_produced = df["Units_Produced"].sum()
total_passed = df["Units_Passed"].sum()
total_failed = df["Units_Failed"].sum()

pass_percent = total_passed / total_produced * 100
fail_percent = total_failed / total_produced * 100

print(f"Total units produced : {total_produced:,}")
print(f"Total units passed   : {total_passed:,}")
print(f"Total units failed   : {total_failed:,}")
print(f"Quality pass %       : {pass_percent:.2f}%")
print(f"Failure %            : {fail_percent:.2f}%")

# ----------------------------------------------------------
# STEP 6: Analysis by product
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 6: PRODUCTION ANALYSIS BY PRODUCT")
print("=" * 60)

# Group rows by product and add up the numbers
product_summary = df.groupby("Product")[["Units_Produced", "Units_Passed", "Units_Failed"]].sum()
# Failure % for each product
product_summary["Failure_%"] = (product_summary["Units_Failed"] /
                                product_summary["Units_Produced"] * 100).round(2)
# Sort from highest production to lowest
product_summary = product_summary.sort_values("Units_Produced", ascending=False)
print(product_summary)

# ----------------------------------------------------------
# STEP 7: Machine-level failure analysis
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 7: MACHINE-LEVEL FAILURE ANALYSIS")
print("=" * 60)

machine_summary = df.groupby("Machine")[["Units_Produced", "Units_Failed"]].sum()
machine_summary["Failure_%"] = (machine_summary["Units_Failed"] /
                                machine_summary["Units_Produced"] * 100).round(2)
machine_summary = machine_summary.sort_values("Units_Failed", ascending=False)
print(machine_summary)

worst_machine = machine_summary["Failure_%"].idxmax()
print(f"\nMachine with the highest failure rate: {worst_machine} "
      f"({machine_summary.loc[worst_machine, 'Failure_%']}%)")

# ----------------------------------------------------------
# STEP 8: Shift-wise production analysis
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 8: SHIFT-WISE PRODUCTION ANALYSIS")
print("=" * 60)

shift_summary = df.groupby("Shift")[["Units_Produced", "Units_Passed", "Units_Failed"]].sum()
shift_summary["Failure_%"] = (shift_summary["Units_Failed"] /
                              shift_summary["Units_Produced"] * 100).round(2)
print(shift_summary)

# ----------------------------------------------------------
# STEP 9: Daily production trend
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 9: DAILY PRODUCTION TREND")
print("=" * 60)

daily_summary = df.groupby("Date")["Units_Produced"].sum()
print("Average daily production:", round(daily_summary.mean(), 1))
print("Highest production day  :", daily_summary.idxmax().date(), "->", daily_summary.max())
print("Lowest production day   :", daily_summary.idxmin().date(), "->", daily_summary.min())

# ----------------------------------------------------------
# STEP 10: Charts
# ----------------------------------------------------------
print("\n" + "=" * 60)
print("STEP 10: CREATING CHARTS")
print("=" * 60)

# Chart 1: Production by product (bar chart)
plt.figure(figsize=(9, 5))
product_summary["Units_Produced"].plot(kind="bar", color="steelblue")
plt.title("Total Production by Product")
plt.xlabel("Product")
plt.ylabel("Units Produced")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "production_by_product.png"), dpi=150)
plt.close()

# Chart 2: Failures by machine (bar chart)
plt.figure(figsize=(9, 5))
machine_summary["Units_Failed"].plot(kind="bar", color="firebrick")
plt.title("Total Failed Units by Machine")
plt.xlabel("Machine")
plt.ylabel("Units Failed")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "failures_by_machine.png"), dpi=150)
plt.close()

# Chart 3: Daily production trend (line chart)
plt.figure(figsize=(10, 5))
daily_summary.plot(kind="line", marker="o", color="darkgreen")
plt.title("Daily Production Trend")
plt.xlabel("Date")
plt.ylabel("Units Produced")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "daily_production_trend.png"), dpi=150)
plt.close()

# Chart 4: Production by shift (bar chart)
plt.figure(figsize=(7, 5))
shift_summary["Units_Produced"].plot(kind="bar", color="darkorange")
plt.title("Total Production by Shift")
plt.xlabel("Shift")
plt.ylabel("Units Produced")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(chart_folder, "production_by_shift.png"), dpi=150)
plt.close()

print("4 charts saved in:", chart_folder)
print("\nAnalysis complete!")
