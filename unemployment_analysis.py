# ============================================================
#  OIBSIP Task 2 — Unemployment Analysis with Python
#  Domain : Data Science
#  Author : Sheza Sajid
# ============================================================

# ---------- 1. Install Libraries (run once in terminal) ----------
# pip install kagglehub[pandas-datasets] pandas numpy matplotlib seaborn plotly

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

print("=" * 60)
print("   OIBSIP — TASK 2 : UNEMPLOYMENT ANALYSIS WITH PYTHON")
print("=" * 60)


# ---------- 2. Load Dataset via KaggleHub ----------
import kagglehub
from kagglehub import KaggleDatasetAdapter

print("\n[INFO] Downloading dataset from Kaggle...")

# Try loading each possible CSV filename in the dataset
possible_files = [
    "Unemployment in India.csv",
    "Unemployment_Rate_upto_11_2020.csv",
    "unemployment_rate_india.csv",
]

df = None
for fname in possible_files:
    try:
        df = kagglehub.load_dataset(
            KaggleDatasetAdapter.PANDAS,
            "gokulrajkmv/unemployment-in-india",
            fname,
        )
        print(f"[INFO] Loaded file: {fname}")
        break
    except Exception:
        continue

# Fallback: download raw files and read manually
if df is None:
    print("[INFO] Trying raw download fallback...")
    import kagglehub as kh
    path = kh.dataset_download("gokulrajkmv/unemployment-in-india")
    import os, glob
    csv_files = glob.glob(os.path.join(path, "**", "*.csv"), recursive=True)
    print(f"[INFO] Found CSVs: {csv_files}")
    if csv_files:
        df = pd.read_csv(csv_files[0])
        print(f"[INFO] Loaded: {csv_files[0]}")
    else:
        raise FileNotFoundError("No CSV found in downloaded dataset.")

print("[INFO] Dataset loaded successfully.")
print(f"Shape : {df.shape}")
print("\nFirst 5 rows:")
print(df.head())
print("\nColumn names:", df.columns.tolist())


# ---------- 3. Data Cleaning & Preprocessing ----------
# Strip whitespace from column names
df.columns = df.columns.str.strip()

print("\n[INFO] Column names after stripping:", df.columns.tolist())
print("\nData Types:\n", df.dtypes)
print("\nMissing Values:\n", df.isnull().sum())

# Drop rows with missing values
df.dropna(inplace=True)

# Rename columns for easier use
df.rename(columns={
    "Region"                            : "State",
    "Date"                              : "Date",
    "Frequency"                         : "Frequency",
    "Estimated Unemployment Rate (%)"   : "Unemployment_Rate",
    "Estimated Employed"                : "Employed",
    "Estimated Labour Participation Rate (%)": "Labour_Participation_Rate",
    "Area"                              : "Area",
}, inplace=True)

# Parse date
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Month"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.strftime("%b")
df["Year"] = df["Date"].dt.year

print("\n[INFO] Cleaned dataset sample:")
print(df.head())
print(f"\nDate Range : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"States Covered : {df['State'].nunique()}")


# ---------- 4. Basic Statistics ----------
print("\n--- Unemployment Rate Statistics ---")
print(df["Unemployment_Rate"].describe().round(2))

avg_by_state = (
    df.groupby("State")["Unemployment_Rate"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)
print("\nTop 5 States by Avg Unemployment Rate:")
print(avg_by_state.head())


# ---------- 5. Visualisations ----------

# ── 5a. National Unemployment Rate Over Time ──────────────────
monthly_avg = (
    df.groupby("Date")["Unemployment_Rate"]
    .mean()
    .reset_index()
    .sort_values("Date")
)

plt.figure(figsize=(14, 5))
plt.plot(monthly_avg["Date"], monthly_avg["Unemployment_Rate"],
         color="#E63946", linewidth=2.2, marker="o", markersize=4)
plt.axvline(pd.Timestamp("2020-03-01"), color="orange",
            linestyle="--", linewidth=1.5, label="COVID-19 Lockdown (Mar 2020)")
plt.fill_between(monthly_avg["Date"], monthly_avg["Unemployment_Rate"],
                 alpha=0.15, color="#E63946")
plt.title("India Unemployment Rate Over Time", fontsize=15, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.legend()
plt.tight_layout()
plt.savefig("unemployment_over_time.png", dpi=150)
plt.show()
print("[INFO] Plot saved: unemployment_over_time.png")


# ── 5b. State-wise Average Unemployment Rate (Bar Chart) ──────
plt.figure(figsize=(13, 8))
colors = ["#E63946" if x == avg_by_state["Unemployment_Rate"].max()
          else "#457B9D" for x in avg_by_state["Unemployment_Rate"]]
bars = plt.barh(avg_by_state["State"], avg_by_state["Unemployment_Rate"],
                color=colors, edgecolor="white")
plt.xlabel("Average Unemployment Rate (%)")
plt.title("State-wise Average Unemployment Rate", fontsize=14, fontweight="bold")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("statewise_unemployment.png", dpi=150)
plt.show()
print("[INFO] Plot saved: statewise_unemployment.png")


# ── 5c. Impact of COVID — Before vs During Lockdown ───────────
df["Period"] = df["Date"].apply(
    lambda d: "During COVID\n(Apr–Jun 2020)"
    if pd.Timestamp("2020-04-01") <= d <= pd.Timestamp("2020-06-30")
    else "Before COVID\n(Jan–Mar 2020)"
    if d < pd.Timestamp("2020-04-01")
    else "After 1st Wave\n(Jul 2020+)"
)

plt.figure(figsize=(9, 5))
order = ["Before COVID\n(Jan–Mar 2020)",
         "During COVID\n(Apr–Jun 2020)",
         "After 1st Wave\n(Jul 2020+)"]
sns.boxplot(data=df[df["Period"].isin(order)],
            x="Period", y="Unemployment_Rate",
            palette=["#2a9d8f", "#e76f51", "#457B9D"],
            order=order, width=0.5)
plt.title("Unemployment Rate: Before, During & After COVID Lockdown",
          fontsize=13, fontweight="bold")
plt.xlabel("")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()
plt.savefig("covid_impact.png", dpi=150)
plt.show()
print("[INFO] Plot saved: covid_impact.png")


# ── 5d. Rural vs Urban Unemployment Rate ─────────────────────
if "Area" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.lineplot(data=df.sort_values("Date"),
                 x="Date", y="Unemployment_Rate",
                 hue="Area", palette=["#E63946", "#457B9D"], linewidth=2)
    plt.axvline(pd.Timestamp("2020-03-01"), color="orange",
                linestyle="--", linewidth=1.3, label="Lockdown Start")
    plt.title("Rural vs Urban Unemployment Rate Over Time",
              fontsize=13, fontweight="bold")
    plt.xlabel("Date")
    plt.ylabel("Unemployment Rate (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("rural_vs_urban.png", dpi=150)
    plt.show()
    print("[INFO] Plot saved: rural_vs_urban.png")


# ── 5e. Correlation Heatmap ───────────────────────────────────
plt.figure(figsize=(7, 5))
corr_cols = ["Unemployment_Rate", "Employed", "Labour_Participation_Rate"]
corr = df[corr_cols].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f",
            linewidths=0.5, square=True)
plt.title("Correlation Heatmap", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("correlation_heatmap.png", dpi=150)
plt.show()
print("[INFO] Plot saved: correlation_heatmap.png")


# ── 5f. Monthly Average Unemployment (all years) ─────────────
month_order = ["Jan","Feb","Mar","Apr","May","Jun",
               "Jul","Aug","Sep","Oct","Nov","Dec"]
monthly = df.groupby("Month_Name")["Unemployment_Rate"].mean().reindex(month_order)

plt.figure(figsize=(11, 5))
bars = plt.bar(monthly.index, monthly.values,
               color=sns.color_palette("RdYlGn_r", 12),
               edgecolor="white", width=0.6)
plt.xlabel("Month")
plt.ylabel("Avg Unemployment Rate (%)")
plt.title("Average Unemployment Rate by Month (All Years)",
          fontsize=13, fontweight="bold")
for bar, val in zip(bars, monthly.values):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
             f"{val:.1f}%", ha="center", va="bottom", fontsize=9)
plt.tight_layout()
plt.savefig("monthly_avg.png", dpi=150)
plt.show()
print("[INFO] Plot saved: monthly_avg.png")


# ---------- 6. Key Insights ----------
print("\n" + "=" * 60)
print("              KEY INSIGHTS")
print("=" * 60)
before = df[df["Date"] < "2020-04-01"]["Unemployment_Rate"].mean()
during = df[(df["Date"] >= "2020-04-01") &
            (df["Date"] <= "2020-06-30")]["Unemployment_Rate"].mean()
after  = df[df["Date"] > "2020-06-30"]["Unemployment_Rate"].mean()

print(f"  Avg Unemployment BEFORE COVID  : {before:.2f}%")
print(f"  Avg Unemployment DURING COVID  : {during:.2f}%")
print(f"  Avg Unemployment AFTER 1st Wave: {after:.2f}%")
print(f"  Peak increase during lockdown  : +{during - before:.2f} percentage points")
print(f"\n  Highest unemployment state : {avg_by_state.iloc[0]['State']}"
      f"  ({avg_by_state.iloc[0]['Unemployment_Rate']:.2f}%)")
print(f"  Lowest  unemployment state : {avg_by_state.iloc[-1]['State']}"
      f"  ({avg_by_state.iloc[-1]['Unemployment_Rate']:.2f}%)")
print("=" * 60)
print("\n[DONE] Task 2 complete! All plots saved in the current folder.")
