# max.py

import streamlit as st
from maxagent import calculate_max_profit

# Page config
st.set_page_config(
    page_title="Max Profit Problem",
    page_icon="🚀",
    layout="wide"
)

# Title
st.title("🚀 Max Profit Problem (Mars Property Builder)")
st.write(
    "Find the optimal mix of properties to **maximize earnings** "
    "within the given time constraint."
)

# Property cards
col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        "🎭 **Theatre**\n\n"
        "• Build Time: 5 units\n"
        "• Earnings: $1500 / unit"
    )

with col2:
    st.info(
        "🍺 **Pub**\n\n"
        "• Build Time: 4 units\n"
        "• Earnings: $1000 / unit"
    )

with col3:
    st.info(
        "🏢 **Commercial Park**\n\n"
        "• Build Time: 10 units\n"
        "• Earnings: $2000 / unit"
    )

st.divider()

# Input
time_units = st.number_input(
    "⏱️ Enter Total Time Units",
    min_value=1,
    step=1
)

# Button
if st.button("💰 Calculate Maximum Profit"):
    result = calculate_max_profit(time_units)

    st.success(f"💵 **Maximum Profit: ${result['profit']}**")

    # Output cards
    c1, c2, c3 = st.columns(3)
    c1.metric("🎭 Theatres", result["T"])
    c2.metric("🍺 Pubs", result["P"])
    c3.metric("🏢 Commercial Parks", result["C"])

    st.subheader("📊 Earnings Breakdown")
    st.write(f"- Theatre → Count: {result['T']}, Total: ${result['T']*1500*result['operational_time']}")
    st.write(f"- Pub → Count: {result['P']}, Total: ${result['P']*1000*result['operational_time']}")
    st.write(f"- Commercial Park → Count: {result['C']}, Total: ${result['C']*2000*result['operational_time']}")

    st.subheader("⏱️ Time Summary")
    st.write(f"- Build Time: {result['build_time']} units")
    st.write(f"- Operational Time: {result['operational_time']} units")
