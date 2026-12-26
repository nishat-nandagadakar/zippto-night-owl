import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zippto Night Owl", layout="wide", page_icon="🦉")

st.title("🦉 Zippto Night Owl Dashboard")
st.caption("Are late-night orders making or losing money? | Night = 12 AM - 4 AM | Since 28 Sep 2026")
st.divider()

city = pd.read_csv("q2_net_gmv_by_city.csv")
margin = pd.read_csv("q7_city_night_margin.csv")
exp = pd.read_csv("q12_experiment.csv")
ans = pd.read_csv("answers_table.csv")

city["Net GMV (Cr)"] = (city["net_GMV"] / 10000000).round(2)
city["GMV (Cr)"] = (city["GMV"] / 10000000).round(2)

# KPI Cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Total Net GMV", f"₹{city['Net GMV (Cr)'].sum():.2f} Cr")
c2.metric("🏙️ Top City", "Bengaluru", "₹3.21 Cr")
c3.metric("📉 Worst Night Margin", "-₹52.14", "Hyderabad / order")
c4.metric("🚀 Free Delivery Lift", "+14.9%", "orders per user")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("💰 Net GMV by City")
    selected = st.selectbox("Select city", ["All"] + city["city_clean"].tolist())
    show = city if selected == "All" else city[city["city_clean"] == selected]
    st.dataframe(show[["city_clean", "GMV (Cr)", "Net GMV (Cr)"]].rename(columns={"city_clean": "City"}), hide_index=True, use_container_width=True)

with right:
    st.subheader("📊 Net GMV Chart (Crore ₹)")
    st.bar_chart(city.set_index("city_clean")["Net GMV (Cr)"], color="#7C3AED", height=320)

st.divider()
left2, right2 = st.columns(2)

with left2:
    st.subheader("🌙 Night Margin by City")
    st.dataframe(margin, hide_index=True, use_container_width=True)
    st.error("❌ All cities lose money at night. Hyderabad worst: -₹52.14 per order")

with right2:
    st.subheader("📉 Margin per Night Order (₹)")
    st.bar_chart(margin.set_index("city")["contribution_per_night_order"], color="#EF4444", height=320)

st.divider()
left3, right3 = st.columns(2)

with left3:
    st.subheader("🧪 Experiment: Free Delivery")
    st.dataframe(exp, hide_index=True, use_container_width=True)
    st.success("✅ Free delivery increased night orders by about 14.9%")

with right3:
    st.subheader("📈 Orders per User")
    st.bar_chart(exp.set_index("experiment_group")["orders_per_user"], color="#10B981", height=320)

st.divider()
st.subheader("📋 12 Questions - Final Answers")
st.dataframe(ans, hide_index=True, use_container_width=True)
st.info("📌 Decision: Do not push free night delivery in Hyderabad first. Fix night margin before scaling.")