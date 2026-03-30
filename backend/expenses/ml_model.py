import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


# =========================
# 🔹 PREDICTION (LINEAR REGRESSION)
# =========================
def predict_expense(expenses):
    if not expenses:
        return 0

    X = []
    y = []

    for i, e in enumerate(expenses):
        X.append([i])
        y.append(e.amount)

    X = np.array(X)
    y = np.array(y)

    model = LinearRegression()
    model.fit(X, y)

    next_index = np.array([[len(X)]])
    prediction = model.predict(next_index)[0]

    return round(float(prediction), 2)


# =========================
# 🔹 TREND ANALYSIS
# =========================
def analyze_trend(expenses):
    if len(expenses) < 2:
        return "Not enough data"

    amounts = [e.amount for e in expenses]

    if amounts[-1] > amounts[0]:
        return "📈 Spending Increasing"
    else:
        return "📉 Spending Decreasing"


# =========================
# 🔹 BUDGET SUGGESTION
# =========================
def suggest_budget(expenses):
    if not expenses:
        return 0

    avg = sum(e.amount for e in expenses) / len(expenses)
    return round(avg * 0.8, 2)


# =========================
# 🔹 OVERSPENDING ALERT
# =========================
def check_overspending(expenses):
    if not expenses:
        return "No data"

    avg = sum(e.amount for e in expenses) / len(expenses)
    last = expenses[-1].amount

    if last > avg:
        return "⚠️ Overspending Alert!"
    return "✅ Spending Normal"


# =========================
# 🔹 AUTO CATEGORY
# =========================
def auto_categorize(title):
    title = title.lower()

    if "food" in title:
        return "Food"
    elif "travel" in title:
        return "Travel"
    elif "shop" in title:
        return "Shopping"
    else:
        return "Other"