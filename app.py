from pathlib import Path
import json
import pandas as pd
import streamlit as st
root=Path(__file__).resolve().parent
st.set_page_config(page_title="Food Rescue Analytics",layout="wide")
st.title("Food Rescue Logistics & Fair Allocation")
st.caption("Synthetic-data portfolio demonstration | Not original capstone results")
if not (root/"data/metrics.json").exists():
    from run import main
    with st.spinner("Generating synthetic demonstration data"):
        main()
m=json.loads((root/"data/metrics.json").read_text())
a,b,c,d=st.columns(4)
a.metric("Forecast MAE",f"{m['forecast_mae']:.1f}")
b.metric("Available supply",f"{m['supply']:.0f}")
c.metric("Minimum fair fill",f"{m['min_fair_fill']:.1%}")
d.metric("Quarantined rows",m["quarantined_rows"])
alloc=pd.read_csv(root/"data/allocation.csv")
forecasts=pd.read_csv(root/"data/forecasts.csv")
st.subheader("Allocation equity")
st.bar_chart(alloc.set_index("pantry")[["greedy_fill","fair_fill"]])
st.subheader("Demand forecast")
selected=st.selectbox("Pantry",forecasts.pantry.unique())
st.line_chart(forecasts[forecasts.pantry==selected].set_index("week")[["demand","forecast"]])
st.dataframe(alloc,use_container_width=True)
st.download_button("Download allocation",alloc.to_csv(index=False),"allocation.csv")
