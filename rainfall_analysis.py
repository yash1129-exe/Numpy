
# ==========================================
# RAINFALL IN INDIA (1901-2015)
# COMPLETE DATA ANALYSIS PROJECT
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 1. LOAD DATASET

file_path = r"C:\Users\Yash jalindra\Desktop\rainfall in india 1901-2015.csv"

try:
    df = pd.read_csv(file_path)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding="latin1")

print("\n========== DATASET INFORMATION ==========")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# 2. IDENTIFY MONTH COLUMNS

months = [
    "JAN", "FEB", "MAR", "APR", "MAY", "JUN",
    "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"
]

month_columns = [
    col for col in df.columns
    if col.upper() in months
]

if len(month_columns) != 12:
    raise ValueError("All 12 monthly rainfall columns were not found!")

# Convert rainfall columns into numeric values
for col in month_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["YEAR"] = pd.to_numeric(df["YEAR"], errors="coerce")

# 3. CALCULATE ANNUAL RAINFALL

if "ANNUAL" in df.columns:
    df["ANNUAL"] = pd.to_numeric(
        df["ANNUAL"], errors="coerce"
    )
else:
    df["ANNUAL"] = df[month_columns].sum(
        axis=1, min_count=1
    )

# 4. WETTEST AND DRIEST SUBDIVISIONS

print("\n========== WETTEST AND DRIEST SUBDIVISIONS ==========")

region_rainfall = (
    df.groupby("SUBDIVISION")["ANNUAL"]
    .mean()
    .sort_values(ascending=False)
)

print("\nWettest Subdivision:")
print(region_rainfall.head(1))

print("\nTop 5 Wettest Subdivisions:")
print(region_rainfall.head(5))

print("\nDriest Subdivision:")
print(region_rainfall.tail(1))

print("\nTop 5 Driest Subdivisions:")
print(region_rainfall.tail(5))


# 5. MONTH-WISE AVERAGE RAINFALL

print("\n========== MONTH-WISE AVERAGE RAINFALL ==========")

monthly_average = df[month_columns].mean()

print(monthly_average)

# Save monthly average data
monthly_average.to_csv("month_wise_average_rainfall.csv")


# 6. DECADE-WISE AVERAGE RAINFALL

print("\n========== DECADE-WISE AVERAGE RAINFALL ==========")

df["DECADE"] = (df["YEAR"] // 10) * 10

decade_average = (
    df.groupby("DECADE")["ANNUAL"]
    .mean()
)

print(decade_average)

decade_average.to_csv("decade_wise_average_rainfall.csv")


# 7. IDENTIFY DROUGHT YEARS

print("\n========== DROUGHT YEAR IDENTIFICATION ==========")

# Calculate average annual rainfall for each year
yearly_rainfall = (
    df.groupby("YEAR")["ANNUAL"]
    .mean()
    .dropna()
)

# Calculate long-period average rainfall
long_period_average = yearly_rainfall.mean()

# Drought condition: rainfall less than 75% of average
drought_limit = 0.75 * long_period_average

drought_years = yearly_rainfall[
    yearly_rainfall < drought_limit
]

print("\nLong Period Average Rainfall:",
      round(long_period_average, 2), "mm")

print("Drought Threshold:",
      round(drought_limit, 2), "mm")

print("\nDrought Years:")
print(drought_years)

print("\nTotal Drought Years:", len(drought_years))

drought_years.to_csv("drought_years.csv")


# 8. LINE CHART - ANNUAL RAINFALL

plt.figure(figsize=(14, 6))

plt.plot(
    yearly_rainfall.index,
    yearly_rainfall.values,
    color="blue",
    linewidth=1.5,
    label="Annual Average Rainfall"
)

plt.axhline(
    long_period_average,
    color="green",
    linestyle="--",
    label="Long Period Average"
)

plt.axhline(
    drought_limit,
    color="red",
    linestyle="--",
    label="Drought Threshold (75%)"
)

plt.title("Annual Rainfall in India (1901-2015)")
plt.xlabel("Year")
plt.ylabel("Average Rainfall (mm)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("annual_rainfall_line_chart.png", dpi=300)
plt.show()


# 9. BAR CHART - REGION-WISE RAINFALL

plt.figure(figsize=(15, 7))

region_rainfall.sort_values().plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Average Annual Rainfall by Region")
plt.xlabel("Subdivision")
plt.ylabel("Average Rainfall (mm)")
plt.xticks(rotation=90)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("region_wise_rainfall_bar_chart.png", dpi=300)
plt.show()


# 10. MONTH-WISE RAINFALL BAR CHART

plt.figure(figsize=(12, 6))

monthly_average.plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Month-wise Average Rainfall in India")
plt.xlabel("Month")
plt.ylabel("Average Rainfall (mm)")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("monthly_average_rainfall.png", dpi=300)
plt.show()


# 11. DECADE-WISE RAINFALL LINE CHART

plt.figure(figsize=(12, 6))

decade_average.plot(
    kind="line",
    marker="o",
    color="purple",
    linewidth=2
)

plt.title("Decade-wise Average Rainfall")
plt.xlabel("Decade")
plt.ylabel("Average Rainfall (mm)")
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig("decade_average_rainfall.png", dpi=300)
plt.show()


# 12. SAVE COMPLETE ANALYSIS

region_rainfall.to_csv("region_wise_average_rainfall.csv")

yearly_rainfall.to_csv("annual_rainfall.csv")

print("\n========== ANALYSIS COMPLETED ==========")
print("All calculations and graphs generated successfully!")

print("\nGenerated Files:")
print("1. month_wise_average_rainfall.csv")
print("2. decade_wise_average_rainfall.csv")
print("3. drought_years.csv")
print("4. region_wise_average_rainfall.csv")
print("5. annual_rainfall.csv")
print("6. annual_rainfall_line_chart.png")
print("7. region_wise_rainfall_bar_chart.png")
print("8. monthly_average_rainfall.png")
print("9. decade_average_rainfall.png")
