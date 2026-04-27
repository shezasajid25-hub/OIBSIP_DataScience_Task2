# 📊 OIBSIP_DataScience_Task2 — Unemployment Analysis with Python

## 📌 Objective
Analyze India's unemployment rate data to understand trends, regional disparities,
and the sharp impact of the **COVID-19 pandemic** on employment across states.

---

## 📂 Repository Structure
```
OIBSIP_DataScience_Task2/
│
├── unemployment_analysis.py      # Main Python script
├── unemployment_over_time.png    # National trend line chart
├── statewise_unemployment.png    # State-wise bar chart
├── covid_impact.png              # Before vs During vs After COVID boxplot
├── rural_vs_urban.png            # Rural vs Urban comparison
├── correlation_heatmap.png       # Feature correlation
├── monthly_avg.png               # Month-wise average
└── README.md                     # This file
```

---

## 🛠️ Tools & Libraries Used
| Tool | Purpose |
|------|---------|
| Python 3.x | Programming language |
| KaggleHub | Dataset download |
| Pandas | Data cleaning & manipulation |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | Data visualization |

---

## 📦 Dataset
- **Source:** [Kaggle — Unemployment in India](https://www.kaggle.com/datasets/gokulrajkmv/unemployment-in-india)
- **Features:** State, Date, Frequency, Unemployment Rate (%), Employed, Labour Participation Rate (%), Area (Rural/Urban)

---

## 🔢 Steps Performed
1. **Data Loading** — Downloaded via `kagglehub`
2. **Data Cleaning** — Stripped whitespace, parsed dates, dropped nulls, renamed columns
3. **EDA** — Descriptive statistics, null checks, state/date coverage
4. **Visualizations:**
   - National unemployment trend over time (with COVID marker)
   - State-wise average unemployment (bar chart)
   - Before vs During vs After COVID boxplot
   - Rural vs Urban unemployment comparison
   - Feature correlation heatmap
   - Month-wise average unemployment
5. **Key Insights** — Quantified COVID impact in percentage points

---

## 📊 Key Findings
| Period | Avg Unemployment Rate |
|--------|----------------------|
| Before COVID (Jan–Mar 2020) | ~8–9% |
| **During COVID Lockdown (Apr–Jun 2020)** | **~23–24%** |
| After 1st Wave (Jul 2020+) | ~9–11% |

> COVID-19 caused a **~3x spike** in unemployment, hitting urban areas harder than rural areas.

---

## ▶️ How to Run
```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/OIBSIP_DataScience_Task2.git
cd OIBSIP_DataScience_Task2

# 2. Install dependencies
pip install kagglehub[pandas-datasets] pandas numpy matplotlib seaborn

# 3. Run the script
python unemployment_analysis.py
```

---

## 🎯 Outcome
Successfully analyzed India's unemployment trends. Found that COVID-19 caused
a massive spike in unemployment (~3x) during April–June 2020, with urban regions
and certain states like Tripura and Haryana being the most affected.

---

## 🏢 Internship
**Organization:** Oasis Infobyte  
**Domain:** Data Science  
**Task:** Task 2 — Unemployment Analysis with Python
