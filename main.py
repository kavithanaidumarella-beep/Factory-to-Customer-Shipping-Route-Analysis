



import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ==================================================
# 1. LOAD DATASET
# ==================================================

df = pd.read_csv("Nassau Candy Distributor.csv")

print("Original Dataset Shape:", df.shape)

print("\nShipping Mode Counts:")
print(df["Ship Mode"].value_counts(dropna=False))


# ==================================================
# 2. FACTORY MAPPING
# ==================================================

factory_mapping = {
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",

    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",

    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Fun Dip": "Sugar Shack",
    "Fizzy Lifting Drinks": "Sugar Shack",

    "Everlasting Gobstopper": "Secret Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Wonka Gum": "Secret Factory",

    "Hair Toffee": "The Other Factory",
    "Kazookles": "The Other Factory"
}

df["Product Name"] = df["Product Name"].astype(str).str.strip()

df["Factory"] = df["Product Name"].map(factory_mapping)

print("\nUnmatched Products:")
print(df.loc[df["Factory"].isna(), "Product Name"].unique())

print("Unmatched Factory Records:", df["Factory"].isna().sum())


# ==================================================
# 3. DATE CONVERSION
# ==================================================

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True,
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    dayfirst=True,
    errors="coerce"
)


# ==================================================
# 4. LEAD TIME CALCULATION
# ==================================================

df["Lead Time"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

valid_df = df[
    df["Lead Time"].notna() &
    (df["Lead Time"] >= 0)
].copy()

print("\nTotal Records:", len(df))
print("Valid Lead Time Records:", len(valid_df))
print("Invalid Lead Time Records:", len(df) - len(valid_df))


# ==================================================
# 5. ROUTE CREATION
# ==================================================

valid_df["Route"] = (
    valid_df["Factory"].fillna("Unknown Factory")
    + " -> "
    + valid_df["State/Province"].fillna("Unknown State").astype(str)
)


# ==================================================
# 6. CREATE ONE COMPACT DASHBOARD
# ==================================================

fig, axes = plt.subplots(
    2, 2,
    figsize=(12, 7.5)
)

fig.suptitle(
    "NASSAU CANDY DISTRIBUTOR - SHIPPING ROUTE ANALYSIS",
    fontsize=12,
    fontweight="bold"
)

# Small font sizes
TITLE_SIZE = 9
LABEL_SIZE = 7
TICK_SIZE = 6
VALUE_SIZE = 6


# ==================================================
# GRAPH 1: AVERAGE LEAD TIME BY SHIP MODE
# ==================================================

ship_mode_data = (
    valid_df.groupby("Ship Mode")["Lead Time"]
    .mean()
    .sort_values(ascending=False)
)

ax = axes[0, 0]

colors = [
    "#E76F51",
    "#2A9D8F",
    "#457B9D",
    "#E9C46A"
]

bars = ax.bar(
    ship_mode_data.index,
    ship_mode_data.values,
    color=colors[:len(ship_mode_data)],
    width=0.6
)

ax.set_title(
    "Average Lead Time by Ship Mode",
    fontsize=TITLE_SIZE
)

ax.set_xlabel("Ship Mode", fontsize=LABEL_SIZE)
ax.set_ylabel("Average Days", fontsize=LABEL_SIZE)

ax.tick_params(axis="both", labelsize=TICK_SIZE)
ax.tick_params(axis="x", rotation=10)

ax.grid(axis="y", linestyle="--", alpha=0.3)

for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.1f}",
        ha="center",
        va="bottom",
        fontsize=VALUE_SIZE
    )


# ==================================================
# GRAPH 2: AVERAGE LEAD TIME BY FACTORY
# ==================================================

factory_data = (
    valid_df.dropna(subset=["Factory"])
    .groupby("Factory")["Lead Time"]
    .mean()
    .sort_values()
)

ax = axes[0, 1]

factory_colors = [
    "#6A4C93",
    "#1982C4",
    "#8AC926",
    "#FFCA3A",
    "#FF595E"
]

bars = ax.barh(
    factory_data.index,
    factory_data.values,
    color=factory_colors[:len(factory_data)]
)

ax.set_title(
    "Average Lead Time by Factory",
    fontsize=TITLE_SIZE
)

ax.set_xlabel("Average Days", fontsize=LABEL_SIZE)

ax.tick_params(axis="both", labelsize=TICK_SIZE)

ax.grid(axis="x", linestyle="--", alpha=0.3)

for bar in bars:
    width = bar.get_width()

    ax.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {width:.1f}",
        va="center",
        fontsize=VALUE_SIZE
    )


# ==================================================
# GRAPH 3: TOP 10 SLOWEST ROUTES
# ==================================================

route_data = (
    valid_df.groupby("Route")["Lead Time"]
    .mean()
    .nlargest(10)
    .sort_values()
)

ax = axes[1, 0]

bars = ax.barh(
    route_data.index,
    route_data.values,
    color="#F4A261"
)

ax.set_title(
    "Top 10 Slowest Factory-to-State Routes",
    fontsize=TITLE_SIZE
)

ax.set_xlabel("Average Days", fontsize=LABEL_SIZE)

ax.tick_params(axis="both", labelsize=5)

ax.grid(axis="x", linestyle="--", alpha=0.3)

for bar in bars:
    width = bar.get_width()

    ax.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {width:.1f}",
        va="center",
        fontsize=VALUE_SIZE
    )


# ==================================================
# GRAPH 4: MONTHLY ORDER TRENDS
# ==================================================

monthly_orders = (
    valid_df.dropna(subset=["Order Date"])
    .set_index("Order Date")
    .resample("ME")["Order ID"]
    .nunique()
)

ax = axes[1, 1]

ax.plot(
    monthly_orders.index,
    monthly_orders.values,
    marker="o",
    markersize=3,
    linewidth=1.5,
    color="#4361EE"
)

ax.fill_between(
    monthly_orders.index,
    monthly_orders.values,
    alpha=0.12,
    color="#4361EE"
)

ax.set_title(
    "Monthly Order Trends",
    fontsize=TITLE_SIZE
)

ax.set_xlabel("Month", fontsize=LABEL_SIZE)
ax.set_ylabel("Number of Orders", fontsize=LABEL_SIZE)

ax.tick_params(axis="both", labelsize=TICK_SIZE)
ax.tick_params(axis="x", rotation=30)

ax.xaxis.set_major_locator(
    mdates.AutoDateLocator(
        minticks=3,
        maxticks=6
    )
)

ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

ax.grid(True, linestyle="--", alpha=0.3)


# ==================================================
# 7. DASHBOARD LAYOUT
# ==================================================

plt.subplots_adjust(
    left=0.12,
    right=0.97,
    top=0.89,
    bottom=0.11,
    wspace=0.32,
    hspace=0.40
)

# Save dashboard
plt.savefig(
    "Nassau_Candy_Final_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==================================================
# 8. SAVE PROCESSED DATASET
# ==================================================

df.to_csv(
    "Nassau_Candy_Processed_Data.csv",
    index=False
)


# ==================================================
# 9. ANALYSIS SUMMARY
# ==================================================

summary = pd.DataFrame({
    "Metric": [
        "Total Dataset Records",
        "Valid Lead Time Records",
        "Invalid Lead Time Records",
        "Unmatched Factory Records",
        "Number of Factories",
        "Number of Shipping Modes",
        "Average Lead Time (Days)",
        "Minimum Lead Time (Days)",
        "Maximum Lead Time (Days)"
    ],

    "Value": [
        len(df),
        len(valid_df),
        len(df) - len(valid_df),
        df["Factory"].isna().sum(),
        df["Factory"].nunique(),
        valid_df["Ship Mode"].nunique(),
        valid_df["Lead Time"].mean(),
        valid_df["Lead Time"].min(),
        valid_df["Lead Time"].max()
    ]
})

summary.to_csv(
    "Nassau_Candy_Analysis_Summary.csv",
    index=False
)


# ==================================================
# 10. FINAL OUTPUT
# ==================================================

print("\n========================================")
print("PROJECT COMPLETED SUCCESSFULLY")
print("========================================")

print("\nGenerated Files:")

print("1. Nassau_Candy_Final_Dashboard.png")
print("2. Nassau_Candy_Processed_Data.csv")
print("3. Nassau_Candy_Analysis_Summary.csv")

print("\nANALYSIS SUMMARY")

print(summary.to_string(index=False))
