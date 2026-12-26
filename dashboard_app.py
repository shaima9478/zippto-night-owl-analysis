import streamlit as st
import pandas as pd
from io import StringIO

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("Zippto Night Owl — Performance & Experiment Dashboard")

UE_CSV = """city,hour_band,orders,aov_gmv,net_revenue_per_order,rider_cost_per_order,packaging_cost_per_order,night_store_cost_total,night_store_cost_per_order,cm_total,cm_per_order,on_time_pct
Bengaluru,Night (00:00-04:00),10070,475.1,115.65,58.0,7.0,515200.0,51.16,-17823.9,-1.77,80.3
Bengaluru,Day (04:00-24:00),47930,575.3,139.2,35.0,7.0,0.0,0.0,4658796.0,97.2,66.6
Mumbai,Night (00:00-04:00),8973,475.1,114.0,58.0,7.0,515200.0,57.42,-84435.93,-9.41,80.3
Mumbai,Day (04:00-24:00),43027,575.3,139.2,35.0,7.0,0.0,0.0,4182224.4,97.2,66.6
Gurugram,Night (00:00-04:00),5239,475.1,112.69,58.0,7.0,515200.0,98.34,-265355.35,-50.65,80.3
Gurugram,Day (04:00-24:00),25761,575.3,139.2,35.0,7.0,0.0,0.0,2503969.2,97.2,66.6
Hyderabad,Night (00:00-04:00),5061,475.1,114.66,58.0,7.0,515200.0,101.8,-263880.54,-52.14,80.3
Hyderabad,Day (04:00-24:00),27665,575.3,139.2,35.0,7.0,0.0,0.0,2689038.0,97.2,66.6"""

Q_CSV = """Q#,Question,Answer
1,Delivered orders after cleaning (all 16 weeks),"316,981"
2,Net GMV by city since launch (ranked),"1. Bengaluru: ₹32,119,888.75 | 2. Mumbai: ₹29,161,024.59 | 3. Gurugram: ₹17,013,914.02 | 4. Hyderabad: ₹16,812,980.89"
3,Share of orders since launch that are night (%),"16.89% (29,343 / 173,726)"
4,AOV (GMV) of night and day orders since launch,"Night: ₹475.08 | Day: ₹575.30"
5,On-time % for night and day orders since launch,"Night: 80.31% | Day: 66.58%"
6,Contribution margin per order since launch,"Night: -₹21.52 | Day: +₹97.17"
7,City with most negative CM per night order,"Hyderabad (-₹52.14 / order)"
8,Night repeat rate (>=2 night orders since launch),"85.72% (7,687 / 8,968)"
9,Refund rate (|refunded GMV| / delivered GMV),"Night: 3.71% | Day: 1.66%"
10,Duplicate order rows removed,"3,702 (by order_id; 1,133 exact)"
11,Raw rows with timestamps in UTC,"102,224"
12,Experiment: night orders/assigned user & % lift,"free_delivery: 0.7467 | control: 0.6501 | Lift: +14.85% (p=1.66e-10)" """

ue = pd.read_csv(StringIO(UE_CSV))
qs = pd.read_csv(StringIO(Q_CSV))

cities = st.sidebar.multiselect("City", sorted(ue["city"].unique()), default=sorted(ue["city"].unique()))
hbs = st.sidebar.multiselect("Hour Band", sorted(ue["hour_band"].unique()), default=sorted(ue["hour_band"].unique()))

filtered = ue[ue["city"].isin(cities) & ue["hour_band"].isin(hbs)]
total_orders = filtered["orders"].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Orders", f"{total_orders:,}")
c2.metric("Avg CM / Order", f"₹{(filtered['cm_total'].sum()/total_orders):.2f}" if total_orders else "₹0")
c3.metric("Avg AOV (GMV)", f"₹{(filtered['aov_gmv']*filtered['orders']).sum()/total_orders:.2f}" if total_orders else "₹0")
c4.metric("Avg On-Time %", f"{(filtered['on_time_pct']*filtered['orders']).sum()/total_orders:.2f}%" if total_orders else "0%")

st.subheader("Unit Economics by City & Hour Band")
st.dataframe(filtered, use_container_width=True)

st.subheader("12 Business Questions Summary")
st.dataframe(qs, use_container_width=True)
