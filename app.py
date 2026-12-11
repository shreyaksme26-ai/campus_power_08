import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time
from streamlit_autorefresh import st_autorefresh

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Campus Power IQ",
    page_icon="⚡",
    layout="wide"
)
# LIVE DASHBOARD REFRESH

st_autorefresh(
    interval=5000,
    limit=None,
    key="live_refresh"
)

st.sidebar.success("🟢 LIVE MONITORING ACTIVE")

st.title("⚡ CAMPUS POWER IQ")
st.subheader("Smart Campus Power Quality & Load Intelligence")
st.markdown(
    """
    <div style="
        background-color:#0d3325;
        padding:12px;
        border-radius:10px;
        color:#00ff99;
        font-size:18px;
        font-weight:bold;">
        🟢 SYSTEM ONLINE | LIVE SIMULATED MONITORING
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "An intelligent monitoring system that analyzes campus "
    "electricity consumption, detects abnormalities and "
    "provides energy-saving recommendations."
)

st.divider()

# ==========================================
# 2. GENERATE SIMULATED ELECTRICAL DATA
# ==========================================

np.random.seed(int(time.time()))

buildings = [
    "Mechanical Block",
    "Computer Science Block",
    "Library",
    "Laboratory Block"
]

data = []

for building in buildings:

    for hour in range(24):

        voltage = np.random.normal(230, 5)
        current = np.random.uniform(10, 40)
        frequency = np.random.normal(50, 0.1)
        power_factor = np.random.uniform(0.75, 0.99)
        thd = np.random.uniform(2, 8)

        # Single-phase active power in kW
        power = voltage * current * power_factor / 1000

        # Introduce occasional abnormal readings
        if hour == 13 and building == "Laboratory Block":
            voltage = 255

        if hour == 14 and building == "Mechanical Block":
            power_factor = 0.72

        if hour == 12:
            power *= 1.5

        data.append([
            building,
            hour,
            round(voltage, 2),
            round(current, 2),
            round(frequency, 2),
            round(power, 2),
            round(power_factor, 2),
            round(thd, 2),
            "Online"
        ])

df = pd.DataFrame(
    data,
    columns=[
        "Building",
        "Hour",
        "Voltage",
        "Current",
        "Frequency",
        "Power",
        "Power Factor",
        "THD",
        "Meter Status"
    ]
)

# ==========================================
# 3. SIDEBAR FILTER
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

selected_building = st.sidebar.selectbox(
    "Select Building",
    ["All Buildings"] + buildings
)

if selected_building == "All Buildings":
    filtered = df.copy()
else:
    filtered = df[df["Building"] == selected_building]

# ==========================================
# 4. CAMPUS OVERVIEW
# ==========================================

st.header("📊 Campus Energy Overview")

total_energy = filtered["Power"].sum()
average_voltage = filtered["Voltage"].mean()
average_pf = filtered["Power Factor"].mean()

hourly_load = filtered.groupby("Hour")["Power"].sum()

peak_demand = hourly_load.max()
peak_hour = hourly_load.idxmax()

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Energy (kWh)",
    f"{total_energy:.2f}"
)

c2.metric(
    "Average Voltage",
    f"{average_voltage:.2f} V"
)

c3.metric(
    "Average Power Factor",
    f"{average_pf:.2f}"
)

c4.metric(
    "Peak Demand",
    f"{peak_demand:.2f} kW"
)

st.info(f"Highest demand recorded at {peak_hour}:00")

st.divider()

# ==========================================
# 5. BUILDING-WISE POWER CONSUMPTION
# ==========================================

st.header("🏢 Building-wise Power Analysis")

building_power = (
    df.groupby("Building")["Power"]
    .mean()
    .reset_index()
)

fig1 = px.bar(
    building_power,
    x="Building",
    y="Power",
    color="Building",
    title="Average Power Consumption by Building",
    labels={"Power": "Power (kW)"}
)

st.plotly_chart(fig1, use_container_width=True)
# ==========================================
# INTELLIGENT BUILDING RANKING
# ==========================================

st.header("🏢 Intelligent Building Ranking")

ranking = (
    df.groupby("Building")["Power"]
    .mean()
    .reset_index()
)

ranking.columns = ["Building", "Average Power"]

ranking = ranking.sort_values(
    by="Average Power",
    ascending=False
).reset_index(drop=True)

ranking["Rank"] = ranking.index + 1

high_limit = ranking["Average Power"].quantile(0.75)
moderate_limit = ranking["Average Power"].median()

def get_status(power):

    if power >= high_limit:
        return "🔴 High Consumption"

    elif power >= moderate_limit:
        return "🟡 Moderate Consumption"

    else:
        return "🟢 Normal"

ranking["Status"] = ranking["Average Power"].apply(get_status)

st.dataframe(
    ranking[
        ["Rank", "Building", "Average Power", "Status"]
    ],
    use_container_width=True,
    hide_index=True
)

highest_building = ranking.iloc[0]["Building"]

st.warning(
    f"⚠️ {highest_building} has the highest average power consumption."
)# ==========================================
# SMART ENERGY SAVINGS CALCULATOR
# ==========================================

st.divider()

st.header("💰 Smart Energy Savings Calculator")

st.write(
    "Estimate how much electricity cost can be saved "
    "by shifting flexible electrical loads."
)

col1, col2 = st.columns(2)

with col1:

    flexible_load = st.slider(
        "Flexible Load Available for Shifting (kW)",
        min_value=0,
        max_value=30,
        value=10
    )

    operating_hours = st.slider(
        "Operating Hours per Day",
        min_value=1,
        max_value=24,
        value=8
    )

with col2:

    electricity_rate = st.number_input(
        "Electricity Cost (₹ per kWh)",
        min_value=1.0,
        max_value=100.0,
        value=8.0
    )

    days = st.slider(
        "Working Days per Month",
        min_value=1,
        max_value=31,
        value=25
    )

# Calculate energy shifted

daily_energy_shifted = flexible_load * operating_hours

monthly_energy_shifted = daily_energy_shifted * days

# Estimated cost of shifted energy

monthly_cost = monthly_energy_shifted * electricity_rate

# Calculate estimated peak reduction

new_peak = max(0, peak_demand - flexible_load)

# Display results

st.subheader("📊 Estimated Savings Results")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Monthly Energy Shifted",
    f"{monthly_energy_shifted:.2f} kWh"
)

c2.metric(
    "Estimated Monthly Energy Cost",
    f"₹{monthly_cost:,.2f}"
)

c3.metric(
    "Estimated New Peak Demand",
    f"{new_peak:.2f} kW",
    delta=f"-{min(flexible_load, peak_demand):.2f} kW"
)

st.success(
    f"Potential peak demand reduction: "
    f"{min(flexible_load, peak_demand):.2f} kW"
)

st.info(
    "Note: This is an illustrative load-shifting estimate. "
    "It assumes the selected flexible load is operating during "
    "the peak period and is shifted without being replaced by "
    "another load during that period. Energy cost savings depend "
    "on the actual tariff structure."
)# ==========================================
# INTELLIGENT ENERGY RECOMMENDATION ENGINE
# ==========================================

st.divider()

st.header("🧠 Intelligent Energy Recommendation Engine")

st.write(
    "The system analyzes electrical measurements and "
    "automatically ranks corrective actions based on "
    "severity and operational importance."
)

recommendations = []

# Analyze voltage
high_voltage = filtered[filtered["Voltage"] > 253]
low_voltage = filtered[filtered["Voltage"] < 207]

if not high_voltage.empty:

    recommendations.append({
        "Problem": "High Voltage",
        "Priority": "HIGH",
        "Affected Buildings": ", ".join(
            high_voltage["Building"].unique()
        ),
        "Recommended Action":
            "Inspect voltage regulation equipment and supply conditions.",
        "Reason":
            f"{len(high_voltage)} high-voltage readings detected."
    })

if not low_voltage.empty:

    recommendations.append({
        "Problem": "Low Voltage",
        "Priority": "HIGH",
        "Affected Buildings": ", ".join(
            low_voltage["Building"].unique()
        ),
        "Recommended Action":
            "Inspect supply voltage, cable connections and loading conditions.",
        "Reason":
            f"{len(low_voltage)} low-voltage readings detected."
    })

# Analyze power factor
low_pf = filtered[filtered["Power Factor"] < 0.85]

if not low_pf.empty:

    recommendations.append({
        "Problem": "Low Power Factor",
        "Priority": "HIGH",
        "Affected Buildings": ", ".join(
            low_pf["Building"].unique()
        ),
        "Recommended Action":
            "Inspect reactive power compensation and capacitor banks.",
        "Reason":
            f"{len(low_pf)} low power factor readings detected."
    })

# Analyze harmonics
high_thd = filtered[filtered["THD"] > 5]

if not high_thd.empty:

    recommendations.append({
        "Problem": "High Harmonic Distortion",
        "Priority": "MEDIUM",
        "Affected Buildings": ", ".join(
            high_thd["Building"].unique()
        ),
        "Recommended Action":
            "Inspect nonlinear electrical loads and consider a harmonic audit.",
        "Reason":
            f"{len(high_thd)} high THD readings detected."
    })

# Analyze frequency
frequency_abnormal = filtered[
    (filtered["Frequency"] < 49.5) |
    (filtered["Frequency"] > 50.5)
]

if not frequency_abnormal.empty:

    recommendations.append({
        "Problem": "Frequency Variation",
        "Priority": "HIGH",
        "Affected Buildings": ", ".join(
            frequency_abnormal["Building"].unique()
        ),
        "Recommended Action":
            "Investigate the supply frequency and coordinate with the electricity provider.",
        "Reason":
            f"{len(frequency_abnormal)} abnormal frequency readings detected."
    })

# Analyze peak demand
if peak_demand > 25:

    recommendations.append({
        "Problem": "High Peak Demand",
        "Priority": "MEDIUM",
        "Affected Buildings": "Campus",
        "Recommended Action":
            "Reschedule flexible laboratory equipment and non-essential loads.",
        "Reason":
            f"Peak demand reached {peak_demand:.2f} kW at {peak_hour}:00."
    })

# Display recommendations
if recommendations:

    priority_order = {
        "HIGH": 1,
        "MEDIUM": 2,
        "LOW": 3
    }

    recommendations.sort(
        key=lambda x: priority_order[x["Priority"]]
    )

    recommendation_df = pd.DataFrame(recommendations)

    st.success(
        f"{len(recommendations)} corrective action(s) identified."
    )

    for index, item in enumerate(recommendations, start=1):

        with st.expander(
            f"{index}. {item['Problem']} - {item['Priority']} PRIORITY",
            expanded=(index == 1)
        ):

            st.write("**Affected Buildings:**")
            st.write(item["Affected Buildings"])

            st.write("**Why was this detected?**")
            st.write(item["Reason"])

            st.write("**Recommended Corrective Action:**")
            st.info(item["Recommended Action"])

    st.subheader("📊 Corrective Action Priority Table")

    st.dataframe(
        recommendation_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.success(
        "No major electrical abnormalities detected. "
        "Continue routine monitoring."
    )

st.caption(
    "Recommendation engine uses predefined electrical "
    "thresholds and rule-based analysis. All readings "
    "are simulated for this prototype."
)

# ==========================================
# 6. HOURLY LOAD TREND
# ==========================================

st.header("📈 Hourly Electricity Demand")

hourly_data = (
    filtered.groupby("Hour")["Power"]
    .sum()
    .reset_index()
)

fig2 = px.line(
    hourly_data,
    x="Hour",
    y="Power",
    markers=True,
    title="Campus Electricity Demand Throughout the Day",
    labels={
        "Hour": "Time (24-hour format)",
        "Power": "Demand (kW)"
    }
)

st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# 7. VOLTAGE MONITORING
# ==========================================

st.header("🔌 Voltage Monitoring")

fig3 = px.line(
    filtered,
    x="Hour",
    y="Voltage",
    color="Building",
    markers=True,
    title="Voltage Variation Throughout the Day"
)

fig3.add_hline(
    y=253,
    line_dash="dash",
    annotation_text="Upper prototype threshold"
)

fig3.add_hline(
    y=207,
    line_dash="dash",
    annotation_text="Lower prototype threshold"
)

st.plotly_chart(fig3, use_container_width=True)

# ==========================================
# 8. POWER QUALITY ALERTS
# ==========================================

st.header("🚨 Power Quality Alerts")

alerts = []

for _, row in filtered.iterrows():

    if row["Voltage"] < 207 or row["Voltage"] > 253:
        alerts.append(
            f"🔴 Voltage abnormality: {row['Building']} "
            f"at {row['Hour']}:00"
        )

    if row["Power Factor"] < 0.85:
        alerts.append(
            f"🟡 Low power factor: {row['Building']} "
            f"at {row['Hour']}:00"
        )

    if row["Frequency"] < 49.5 or row["Frequency"] > 50.5:
        alerts.append(
            f"🔴 Frequency abnormality: {row['Building']} "
            f"at {row['Hour']}:00"
        )

    if row["THD"] > 5:
        alerts.append(
            f"🟡 High harmonic distortion: {row['Building']} "
            f"at {row['Hour']}:00"
        )

if alerts:

    for alert in alerts:
        st.warning(alert)

    st.error(f"Total abnormal readings: {len(alerts)}")

else:
    st.success("No abnormalities detected.")

# ==========================================
# 9. SMART RECOMMENDATION ENGINE
# ==========================================

st.header("💡 Smart Recommendations")

recommendations = []

if average_pf < 0.85:

    recommendations.append(
        "Low average power factor detected. "
        "Inspect reactive power compensation equipment."
    )

if peak_demand > 60:

    recommendations.append(
        "High peak demand detected. Consider shifting "
        "flexible laboratory loads to off-peak hours."
    )

if filtered["THD"].mean() > 5:

    recommendations.append(
        "High harmonic distortion detected. "
        "Inspect nonlinear loads and consider a power-quality audit."
    )

if recommendations:

    for recommendation in recommendations:
        st.info("💡 " + recommendation)

else:

    st.success(
        "Campus electrical parameters are within the "
        "selected prototype thresholds."
    )

# ==========================================
# 10. BASIC LOAD FORECASTING
# ==========================================

st.header("🔮 Next Hour Load Forecast")

last_three_hours = hourly_data["Power"].tail(3)

predicted_load = last_three_hours.mean()

st.metric(
    "Predicted Next Hour Demand",
    f"{predicted_load:.2f} kW"
)

st.caption(
    "Forecast based on the average demand of the last three hours."
)

# ==========================================
# 11. ELECTRICAL DATA TABLE
# ==========================================

st.header("📋 Electrical Measurement Records")

with st.expander("View Complete Electrical Data"):

    st.dataframe(
        filtered,
        use_container_width=True
    )

# ==========================================
# 12. DOWNLOAD REPORT
# ==========================================

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Electrical Report",
    data=csv_data,
    file_name="campus_power_report.csv",
    mime="text/csv"
)

# ==========================================
# 13. FOOTER
# ==========================================

st.divider()

st.markdown(
    "**CAMPUS POWER IQ** | Smart Campus Energy Intelligence"
)

st.caption(
    "Hackathon Prototype | Electrical measurements are simulated. "
    "Thresholds are illustrative and should be validated before real-world use."
)