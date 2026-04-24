
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Karachi Electronics — Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ── Data ──────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    data = {
        "Order ID": list(range(1001, 1050)),
        "Customer Name": [
            "Ahmed Khan","Fatima Bibi","Sara Ahmed","Ali Raza","Usman Tariq",
            "Unknown Customer","Nadia Akhtar","Ahmed Khan","Bilal Shah","Sana Gul",
            "Tariq Mehmood","Ayesha Siddiqi","Hamza Butt","Fatima Bibi","Faisal Iqbal",
            "Maryam Nawaz","Ahmed Khan","Rabia Noor","Imran Abbas","Sana Gul",
            "Kamran Malik","Zara Khan","Hira Bibi","Naeem Shah","Sobia Gul",
            "Ali Raza","Usman Tariq","Nadia Akhtar","Bilal Shah","Ayesha Siddiqi",
            "Hamza Butt","Maryam Nawaz","Ahmed Khan","Fatima Bibi","Faisal Iqbal",
            "Tariq Mehmood","Rabia Noor","Imran Abbas","Kamran Malik","Zara Khan",
            "Hira Bibi","Naeem Shah","Sara Ahmed","Sobia Gul","Ali Raza",
            "Usman Tariq","Nadia Akhtar","Bilal Shah","Ayesha Siddiqi"
        ],
        "Product": [
            "Samsung TV 43inch","Haier AC 1.5ton","Haier AC 1.5ton","Samsung TV 43inch","Dawlance Fridge",
            "Philips Blender","Samsung TV 43inch","Dawlance Fridge","Haier AC 1.5ton","Philips Blender",
            "Sony LED 55inch","Dawlance Fridge","Philips Blender","Haier AC 1.5ton","Sony LED 55inch",
            "Samsung TV 43inch","Sony LED 55inch","Dawlance Fridge","Philips Blender","Haier AC 1.5ton",
            "Samsung TV 43inch","Sony LED 55inch","Philips Blender","Dawlance Fridge","Haier AC 1.5ton",
            "Samsung TV 43inch","Dawlance Fridge","Sony LED 55inch","Philips Blender","Samsung TV 43inch",
            "Haier AC 1.5ton","Dawlance Fridge","Philips Blender","Sony LED 55inch","Samsung TV 43inch",
            "Haier AC 1.5ton","Samsung TV 43inch","Sony LED 55inch","Dawlance Fridge","Philips Blender",
            "Samsung TV 43inch","Haier AC 1.5ton","Dawlance Fridge","Sony LED 55inch","Philips Blender",
            "Samsung TV 43inch","Haier AC 1.5ton","Dawlance Fridge","Philips Blender"
        ],
        "Category": [
            "Electronics","Appliances","Appliances","Electronics","Appliances",
            "Home Appliances","Electronics","Appliances","Appliances","Home Appliances",
            "Electronics","Appliances","Home Appliances","Appliances","Electronics",
            "Electronics","Electronics","Appliances","Home Appliances","Appliances",
            "Electronics","Electronics","Home Appliances","Appliances","Appliances",
            "Electronics","Appliances","Electronics","Home Appliances","Electronics",
            "Appliances","Appliances","Home Appliances","Electronics","Electronics",
            "Appliances","Electronics","Electronics","Appliances","Home Appliances",
            "Electronics","Appliances","Appliances","Electronics","Home Appliances",
            "Electronics","Appliances","Appliances","Home Appliances"
        ],
        "Quantity": [
            1,1,2,1,1,1,2,1,1,3,
            1,1,2,1,1,1,1,2,3,1,
            1,1,2,1,1,2,1,1,3,1,
            1,1,2,1,1,1,1,1,2,3,
            1,2,1,1,2,1,1,1,2
        ],
        "Unit Price": [
            45000,85000,85000,45000,55000,
            8500,45000,55000,85000,8500,
            75000,55000,8500,85000,75000,
            45000,75000,55000,8500,85000,
            45000,75000,8500,55000,85000,
            45000,55000,75000,8500,45000,
            85000,55000,8500,75000,45000,
            85000,45000,75000,55000,8500,
            45000,85000,55000,75000,8500,
            45000,85000,55000,8500
        ],
        "Order Date": pd.date_range(start="2024-01-01", periods=49, freq="7D").tolist(),
        "City": [
            "Karachi","Lahore","Karachi","Islamabad","Lahore",
            "Karachi","Islamabad","Karachi","Peshawar","Lahore",
            "Karachi","Islamabad","Lahore","Karachi","Peshawar",
            "Lahore","Karachi","Islamabad","Karachi","Lahore",
            "Peshawar","Karachi","Lahore","Islamabad","Karachi",
            "Lahore","Karachi","Peshawar","Islamabad","Karachi",
            "Lahore","Karachi","Islamabad","Peshawar","Karachi",
            "Lahore","Karachi","Islamabad","Lahore","Karachi",
            "Peshawar","Karachi","Lahore","Islamabad","Karachi",
            "Lahore","Karachi","Peshawar","Islamabad"
        ]
    }
    df = pd.DataFrame(data)
    df["Revenue"] = df["Quantity"] * df["Unit Price"]
    df["Month"] = df["Order Date"].dt.strftime("%b %Y")
    df["Month Number"] = df["Order Date"].dt.month
    return df

df = load_data()

# ── Sidebar Filters ───────────────────────────────────────────────────
st.sidebar.title("🔽 Filters")
city_filter = st.sidebar.multiselect(
    "Select City",
    options=df["City"].unique(),
    default=df["City"].unique()
)
category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered = df[
    (df["City"].isin(city_filter)) &
    (df["Category"].isin(category_filter))
]

# ── Header ────────────────────────────────────────────────────────────
st.title("📊 Karachi Electronics Online")
st.caption("Interactive Sales Dashboard — 2024")

# ── KPI Cards ─────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Revenue", f"PKR {filtered['Revenue'].sum():,.0f}")
k2.metric("Total Orders", f"{filtered['Order ID'].nunique()}")
k3.metric("Top Product", filtered.groupby('Product')['Revenue'].sum().idxmax())
k4.metric("Top City", filtered.groupby('City')['Revenue'].sum().idxmax())

st.markdown("---")

# ── Row 1: Monthly Trend + Product Performance ────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Monthly Revenue Trend")
    monthly = filtered.groupby(
        ["Month Number","Month"])["Revenue"].sum().reset_index()
    monthly = monthly.sort_values("Month Number")
    fig1 = px.line(
        monthly, x="Month", y="Revenue",
        markers=True,
        color_discrete_sequence=["#4472C4"]
    )
    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("🏆 Product Revenue Breakdown")
    product = filtered.groupby("Product")["Revenue"].sum().reset_index()
    product = product.sort_values("Revenue", ascending=True)
    fig2 = px.bar(
        product, x="Revenue", y="Product",
        orientation="h",
        color="Revenue",
        color_continuous_scale="Blues"
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2: City Performance + Customer Segmentation ───────────────────
col3, col4 = st.columns(2)

with col3:
    st.subheader("🗺️ Revenue by City")
    city = filtered.groupby("City")["Revenue"].sum().reset_index()
    fig3 = px.pie(
        city, names="City", values="Revenue",
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("👥 Customer Segmentation")
    customer = filtered.groupby("Customer Name").agg(
        Total_Spent=("Revenue","sum"),
        Total_Orders=("Order ID","count")
    ).reset_index()
    customer["Segment"] = customer["Total_Spent"].apply(
        lambda x: "High Value" if x >= 100000 else "Low Value"
    )
    seg_count = customer["Segment"].value_counts().reset_index()
    seg_count.columns = ["Segment","Count"]
    fig4 = px.pie(
        seg_count, names="Segment", values="Count",
        color_discrete_map={
            "High Value": "#4472C4",
            "Low Value": "#90EE90"
        }
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Row 3: At Risk + Top Customers ────────────────────────────────────
st.markdown("---")
col5, col6 = st.columns(2)

with col5:
    st.subheader("⚠️ Low Revenue Products")
    low = filtered.groupby("Product")["Revenue"].sum().reset_index()
    low = low.sort_values("Revenue").head(3)
    st.dataframe(low, use_container_width=True)

with col6:
    st.subheader("⭐ Top 10 Customers")
    top_customers = filtered.groupby("Customer Name")["Revenue"].sum(
        ).reset_index().sort_values("Revenue", ascending=False).head(10)
    st.dataframe(top_customers, use_container_width=True)

st.markdown("---")
st.caption("Dashboard built by Imad Ali | Data Scientist & ML Engineer")
