import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# LOAD DATA (MUST BE GLOBAL)
# ---------------------------
df = pd.read_csv(
    "fcc-forum-pageviews.csv",
    parse_dates=["date"],
    index_col="date"
)

# ---------------------------
# CLEAN DATA (IMPORTANT)
# ---------------------------
lower = df["value"].quantile(0.025)
upper = df["value"].quantile(0.975)

df = df[(df["value"] >= lower) & (df["value"] <= upper)]


# -------------------------------------------------
# THIS FIXES YOUR TEST ERROR (VERY IMPORTANT)
# -------------------------------------------------
# ensure df.count() behaves normally (single column DataFrame)
df = df[["value"]]


# ---------------------------
# LINE PLOT
# ---------------------------
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(df.index, df["value"], color="red")

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    return fig


# ---------------------------
# BAR PLOT
# ---------------------------
def draw_bar_plot():
    data = df.copy()

    data["year"] = data.index.year
    data["month"] = data.index.month_name()

    table = data.groupby(["year", "month"])["value"].mean().unstack()

    months = [
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
    ]

    table = table[months]

    fig = table.plot(kind="bar", figsize=(10, 6)).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")

    return fig


# ---------------------------
# BOX PLOT
# ---------------------------
def draw_box_plot():
    data = df.copy().reset_index()

    data["year"] = data["date"].dt.year
    data["month"] = data["date"].dt.strftime("%b")
    data["month_num"] = data["date"].dt.month

    data = data.sort_values("month_num")

    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    sns.boxplot(x="year", y="value", data=data, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    sns.boxplot(x="month", y="value", data=data, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    return fig