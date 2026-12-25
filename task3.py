
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =================================
# 1. LOAD DATA
# =================================

df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%b")

# =================================
# 2. COLORS
# =================================

BG = "#F5F3E8"
GREEN = "#6B8060"
DARK = "#344638"
SAGE = "#A3B18A"
BEIGE = "#C9B99A"

sns.set_style("whitegrid")

# =================================
# 3. CALCULATIONS
# =================================

total_sales = df["Sales"].sum()
total_orders = len(df)
total_units = df["Quantity"].sum()
average_sales = df["Sales"].mean()

monthly = df.groupby("Month")["Sales"].sum()
monthly = monthly.reindex(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
).dropna()

product_sales = df.groupby("Product")["Sales"].sum().sort_values()
category_sales = df.groupby("Category")["Sales"].sum()
region_sales = df.groupby("Region")["Sales"].sum()
product_units = df.groupby("Product")["Quantity"].sum().sort_values()

# =================================
# 4. DASHBOARD TITLE
# =================================

fig, axes = plt.subplots(
    4, 2,
    figsize=(20, 28),
    facecolor=BG
)

fig.suptitle(
    "SALES ANALYTICS DASHBOARD",
    fontsize=28,
    fontweight="bold",
    color=DARK,
    y=0.985
)

fig.text(
    0.5, 0.955,
    "Business Intelligence | Sales Performance Analysis",
    ha="center",
    fontsize=13,
    color=GREEN
)

# =================================
# 5. KPI CARDS
# =================================

kpis = [
    ("TOTAL REVENUE", f"{total_sales:,.0f}"),
    ("TOTAL ORDERS", f"{total_orders}"),
    ("UNITS SOLD", f"{total_units}"),
    ("AVERAGE SALES", f"{average_sales:,.0f}")
]

positions = [0.15, 0.38, 0.62, 0.85]

for x, (label, value) in zip(positions, kpis):
    fig.text(
        x, 0.905,
        f"{label}\n{value}",
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color=DARK,
        linespacing=1.8,
        bbox=dict(
            boxstyle="round,pad=0.8",
            facecolor="white",
            edgecolor=SAGE,
            linewidth=2
        )
    )

# =================================
# 6. COMMON CHART SETTINGS
# =================================

for ax in axes.flat:
    ax.set_facecolor("white")
    ax.tick_params(axis="both", labelsize=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

# =================================
# 7. MONTHLY SALES TREND
# =================================

ax = axes[0, 0]

ax.plot(
    monthly.index,
    monthly.values,
    marker="o",
    color=GREEN,
    linewidth=3,
    markersize=9
)

ax.fill_between(
    monthly.index,
    monthly.values,
    color=SAGE,
    alpha=0.2
)

ax.set_title("Monthly Sales Trend", fontsize=16, pad=18)
ax.set_ylabel("Sales Amount")

# =================================
# 8. PRODUCT-WISE SALES
# =================================

ax = axes[0, 1]

bars = ax.barh(
    product_sales.index,
    product_sales.values,
    color=SAGE,
    height=0.65
)

ax.bar_label(
    bars,
    fmt="%,.0f",
    padding=5,
    fontsize=10
)

ax.set_title("Product-wise Sales", fontsize=16, pad=18)
ax.set_xlabel("Sales Amount")
ax.tick_params(axis="y", labelsize=10)
ax.margins(x=0.20)

# =================================
# 9. CATEGORY-WISE SALES
# =================================

ax = axes[1, 0]

wedges, _ = ax.pie(
    category_sales.values,
    colors=[GREEN, SAGE, BEIGE],
    startangle=90,
    radius=0.85,
    wedgeprops={"width": 0.4, "edgecolor": "white"}
)

ax.legend(
    wedges,
    [
        f"{name}: {value:,.0f}"
        for name, value in category_sales.items()
    ],
    loc="center left",
    bbox_to_anchor=(0.90, 0.5),
    fontsize=10
)

ax.set_title("Category-wise Sales", fontsize=16, pad=18)

# =================================
# 10. REGIONAL SALES
# =================================

ax = axes[1, 1]

bars = ax.bar(
    region_sales.index,
    region_sales.values,
    color=[SAGE, GREEN, BEIGE, DARK],
    width=0.65
)

ax.bar_label(
    bars,
    fmt="%,.0f",
    padding=5,
    fontsize=10
)

ax.set_title("Regional Sales Performance", fontsize=16, pad=18)
ax.set_ylabel("Sales Amount")
ax.margins(y=0.20)

# =================================
# 11. PRODUCT UNITS SOLD
# =================================

ax = axes[2, 0]

bars = ax.bar(
    product_units.index,
    product_units.values,
    color=GREEN,
    width=0.65
)

ax.bar_label(bars, padding=5, fontsize=10)

ax.set_title("Product-wise Units Sold", fontsize=16, pad=18)
ax.set_ylabel("Quantity")
ax.tick_params(axis="x", rotation=20)
ax.margins(y=0.20)

# =================================
# 12. SALES DISTRIBUTION
# =================================

ax = axes[2, 1]

ax.hist(
    df["Sales"],
    bins=8,
    color=SAGE,
    edgecolor="white"
)

ax.set_title("Sales Distribution", fontsize=16, pad=18)
ax.set_xlabel("Sales Amount")
ax.set_ylabel("Number of Records")

# =================================
# 13. QUANTITY VS SALES
# =================================

ax = axes[3, 0]

colors = {
    "Electronics": GREEN,
    "Furniture": SAGE,
    "Accessories": BEIGE
}

for category, group in df.groupby("Category"):
    ax.scatter(
        group["Quantity"],
        group["Sales"],
        color=colors.get(category, DARK),
        label=category,
        s=90,
        alpha=0.8
    )

ax.set_title("Quantity vs Sales", fontsize=16, pad=18)
ax.set_xlabel("Quantity")
ax.set_ylabel("Sales Amount")
ax.legend(fontsize=10)

# =================================
# 14. CORRELATION HEATMAP
# =================================

ax = axes[3, 1]

correlation = df[["Quantity", "Sales"]].corr()

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="YlGn",
    linewidths=2,
    square=True,
    annot_kws={"size": 13},
    ax=ax
)

ax.set_title("Correlation Heatmap", fontsize=16, pad=18)
ax.tick_params(axis="x", rotation=0)
ax.tick_params(axis="y", rotation=0)

# =================================
# 15. FINAL SPACING
# =================================

fig.subplots_adjust(
    left=0.09,
    right=0.95,
    top=0.84,
    bottom=0.06,
    hspace=0.75,
    wspace=0.30
)

# =================================
# 16. SAVE
# =================================

fig.savefig(
    "sales_dashboard.png",
    dpi=250,
    facecolor=BG,
    bbox_inches="tight"
)

print("DASHBOARD CREATED SUCCESSFULLY!")
print("Total Revenue:", f"{total_sales:,.0f}")
print("Total Orders:", total_orders)
print("Units Sold:", total_units)
print("Average Sales:", f"{average_sales:,.2f}")
print("Saved: sales_dashboard.png")

plt.show()
