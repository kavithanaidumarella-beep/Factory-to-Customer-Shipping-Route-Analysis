
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nassau Candy Shipping Analysis",
    page_icon="🍬",
    layout="wide"
)

st.title("🍬 Factory-to-Customer Shipping Route Efficiency Analysis")

st.markdown(
    "An interactive dashboard for analyzing shipping lead time, "
    "factory performance, route patterns and monthly order trends."
)

st.divider()


# ==========================================
# 2. FACTORY MAPPING
# ==========================================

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


# ==========================================
# 3. LOAD DATASET
# ==========================================

st.sidebar.header("Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV Dataset",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

    elif Path("Nassau Candy Distributor.csv").exists():
        df = pd.read_csv("Nassau Candy Distributor.csv")

    else:
        st.error(
            "Dataset not found. Please upload "
            "'Nassau Candy Distributor.csv'."
        )
        st.stop()

except Exception as e:
    st.error(f"Unable to read dataset: {e}")
    st.stop()


# ==========================================
# 4. CHECK REQUIRED COLUMNS
# ==========================================

required_columns = [
    "Order ID",
    "Order Date",
    "Ship Date",
    "Ship Mode",
    "Product Name",
    "State/Province"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        "Missing required columns: "
        + ", ".join(missing_columns)
    )
    st.stop()


# ==========================================
# 5. DATA PREPROCESSING
# ==========================================

df["Product Name"] = (
    df["Product Name"]
    .astype("string")
    .str.strip()
)

df["Factory"] = df["Product Name"].map(factory_mapping)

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

df["Lead Time"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

valid_df = df[
    df["Lead Time"].notna() &
    (df["Lead Time"] >= 0)
].copy()

if valid_df.empty:
    st.error(
        "No valid shipping records found. "
        "Please check the Order Date and Ship Date columns."
    )
    st.stop()

valid_df["Route"] = (
    valid_df["Factory"].fillna("Unknown Factory")
    + " -> "
    + valid_df["State/Province"].fillna("Unknown State").astype(str)
)


# ==========================================
# 6. PROJECT OVERVIEW
# ==========================================

st.header("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{df['Order ID'].nunique():,}"
)

col2.metric(
    "Valid Records",
    f"{len(valid_df):,}"
)

col3.metric(
    "Average Lead Time",
    f"{valid_df['Lead Time'].mean():.2f} Days"
)

col4.metric(
    "Factories",
    f"{valid_df['Factory'].nunique()}"
)

st.divider()


# ==========================================
# 7. GRAPH SETTINGS
# ==========================================

plt.rcParams.update({
    "font.size": 7,
    "axes.titlesize": 9,
    "axes.labelsize": 7,
    "xtick.labelsize": 6,
    "ytick.labelsize": 6
})

st.header("Shipping Analysis Dashboard")


# ==========================================
# GRAPH 1: SHIP MODE
# ==========================================

st.subheader("1. Average Lead Time by Ship Mode")

ship_mode_data = (
    valid_df.groupby("Ship Mode")["Lead Time"]
    .mean()
    .sort_values()
)

fig1, ax1 = plt.subplots(figsize=(8, 3.5))

ax1.bar(
    ship_mode_data.index.astype(str),
    ship_mode_data.values,
    color="#4C78A8",
    width=0.55
)

ax1.set_title("Average Lead Time by Ship Mode")
ax1.set_xlabel("Ship Mode")
ax1.set_ylabel("Average Lead Time (Days)")

for i, value in enumerate(ship_mode_data.values):
    ax1.text(
        i, value,
        f"{value:.1f}",
        ha="center",
        va="bottom",
        fontsize=6
    )

fig1.tight_layout()
st.pyplot(fig1, use_container_width=True)
plt.close(fig1)

st.divider()


# ==========================================
# GRAPH 2: FACTORY PERFORMANCE
# ==========================================

st.subheader("2. Average Lead Time by Factory")

factory_data = (
    valid_df.dropna(subset=["Factory"])
    .groupby("Factory")["Lead Time"]
    .mean()
    .sort_values()
)

if not factory_data.empty:

    fig2, ax2 = plt.subplots(figsize=(8, 3.5))

    ax2.bar(
        factory_data.index,
        factory_data.values,
        color="#59A14F",
        width=0.55
    )

    ax2.set_title("Average Lead Time by Factory")
    ax2.set_xlabel("Factory")
    ax2.set_ylabel("Average Lead Time (Days)")

    ax2.tick_params(axis="x", rotation=15)

    for i, value in enumerate(factory_data.values):
        ax2.text(
            i, value,
            f"{value:.1f}",
            ha="center",
            va="bottom",
            fontsize=6
        )

    fig2.tight_layout()
    st.pyplot(fig2, use_container_width=True)
    plt.close(fig2)

else:
    st.warning("No factory mapping data available.")

st.divider()


# ==========================================
# GRAPH 3: TOP 10 SLOWEST ROUTES
# ==========================================

st.subheader("3. Top 10 Slowest Factory-to-State Routes")

route_data = (
    valid_df.groupby("Route")["Lead Time"]
    .mean()
    .nlargest(10)
    .sort_values()
)

fig3, ax3 = plt.subplots(figsize=(9, 4))

ax3.barh(
    route_data.index,
    route_data.values,
    color="#E45756"
)

ax3.set_title("Top 10 Slowest Factory-to-State Routes")
ax3.set_xlabel("Average Lead Time (Days)")
ax3.set_ylabel("Factory-to-State Route")

ax3.tick_params(axis="y", labelsize=6)

fig3.tight_layout()
st.pyplot(fig3, use_container_width=True)
plt.close(fig3)

st.divider()


# ==========================================
# GRAPH 4: MONTHLY ORDER TRENDS
# ==========================================

st.subheader("4. Monthly Order Trends")

monthly_data = (
    valid_df.dropna(subset=["Order Date"])
    .set_index("Order Date")
    .resample("MS")["Order ID"]
    .nunique()
)

if not monthly_data.empty:

    fig4, ax4 = plt.subplots(figsize=(9, 3.5))

    ax4.plot(
        monthly_data.index,
        monthly_data.values,
        marker="o",
        linewidth=1.5,
        markersize=3,
        color="#B279A2"
    )

    ax4.set_title("Monthly Order Trends")
    ax4.set_xlabel("Month")
    ax4.set_ylabel("Number of Orders")

    ax4.tick_params(axis="x", rotation=30)

    fig4.tight_layout()
    st.pyplot(fig4, use_container_width=True)
    plt.close(fig4)

else:
    st.warning("No valid order dates available.")


# ==========================================
# 8. DATA SUMMARY
# ==========================================

st.divider()

st.header("Data Summary")

with st.expander("View Processed Dataset"):

    st.dataframe(
        valid_df,
        use_container_width=True
    )

    csv_data = valid_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Processed Dataset",
        data=csv_data,
        file_name="Nassau_Candy_Processed_Data.csv",
        mime="text/csv"
    )


# ==========================================
# 9. CONCLUSION
# ==========================================

st.divider()

st.header("Conclusion")

st.write(
    "This project analyzes shipping lead times, factory-level "
    "performance, factory-to-state route patterns and monthly "
    "order activity. The results provide insights into shipping "
    "operations and help identify areas that may require further "
    "investigation."
)

st.caption(
    "Developed using Python, Pandas, Matplotlib and Streamlit."
)
