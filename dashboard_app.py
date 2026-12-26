import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("Zippto Night Owl — Performance & Experiment Dashboard")

ue = pd.read_csv("outputs/unit_economics_by_city_hour.csv")
exp = pd.read_csv("outputs/experiment_weekly_readout.csv")
qs = pd.read_csv("outputs/q1_to_q12_answers.csv")

cities = st.sidebar.multiselect("City", sorted(ue["city"].unique()), default=sorted(ue["city"].unique()))
hbs = st.sidebar.multiselect("Hour Band", sorted(ue["hour_band"].unique()), default=sorted(ue["hour_band"].unique()))

filtered = ue[ue["city"].isin(cities) & ue["hour_band"].isin(hbs)]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Orders", f"{filtered['orders'].sum():,}")
c2.metric("Avg CM / Order", f"₹{(filtered['cm_total'].sum()/filtered['orders'].sum()):.2f}" if filtered['orders'].sum() else "₹0")
c3.metric("Avg AOV (GMV)", f"₹{(filtered['aov_gmv']*filtered['orders']).sum()/filtered['orders'].sum():.2f}" if filtered['orders'].sum() else "₹0")
c4.metric("Avg On-Time %", f"{(filtered['on_time_pct']*filtered['orders']).sum()/filtered['orders'].sum():.2f}%" if filtered['orders'].sum() else "0%")

st.subheader("Unit Economics by City & Hour Band")
st.dataframe(filtered, use_container_width=True)

st.subheader("Weekly Experiment Readout (Orders per Assigned User)")
st.line_chart(exp.pivot(index="week", columns="experiment_group", values="orders_per_user"))

st.subheader("12 Business Questions Summary")
st.dataframe(qs, use_container_width=True)
