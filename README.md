# ⚡ Campus Power IQ
### Smart Campus Power Quality & Load Intelligence

> **Turning electrical readings into meaningful campus energy insights.**

Campus Power IQ is a Streamlit-based prototype that helps campus facility teams explore electricity consumption, spot unusual power-quality readings, compare building loads, and identify opportunities for better energy management.

It brings simulated meter data from multiple campus buildings into one interactive dashboard—with visual trends, alerts, recommendations, and a simple energy-shifting calculator.

---

## 🌟 The Idea

Campus buildings use electricity in different ways throughout the day. Without a consolidated view, it can be difficult to notice unusual readings, understand when demand is highest, or decide where energy-saving efforts may help.

**Campus Power IQ demonstrates how a central monitoring dashboard could make that information easier to understand.**

The prototype currently models four buildings:
- 🏭 Mechanical Block
- 💻 Computer Science Block
- 📚 Library
- 🧪 Laboratory Block

Each building receives simulated hourly electrical readings over a 24-hour period.

---

## ✨ What You Can Explore

| Dashboard feature | What it does |
| --- | --- |
| 📊 **Campus Energy Overview** | Summarises total energy for the simulated period, average voltage, average power factor, and peak demand. |
| 🏢 **Building-wise Power Analysis** | Compares average power consumption across the four buildings. |
| 🏅 **Intelligent Building Ranking** | Ranks buildings by average power and assigns a simple consumption status. |
| 💰 **Energy Savings Calculator** | Estimates the energy shifted and its illustrative cost using flexible load, operating hours, electricity rate, and working days. |
| 🧠 **Recommendation Engine** | Identifies selected electrical issues and presents corrective-action suggestions with priority levels. |
| 📈 **Hourly Load Trend** | Visualises how combined electricity demand changes during the day. |
| 🔌 **Voltage Monitoring** | Plots voltage readings for each building and displays the prototype voltage limits. |
| 🚨 **Power Quality Alerts** | Highlights readings that cross the configured voltage, power-factor, frequency, or THD thresholds. |
| 🔮 **Next-hour Load Estimate** | Uses the average of the last three hourly demand values as a simple estimate. |
| 📋 **Measurement Records** | Lets users inspect the filtered electrical readings and download them as a CSV report. |

---

## ⚙️ How It Works

The current version follows a straightforward workflow:

1. **Generate sample readings** – Python creates simulated voltage, current, frequency, power-factor, and total harmonic distortion (THD) values for each building and hour.
2. **Calculate electrical metrics** – The app derives active power and summarises the readings.
3. **Filter the view** – Select one building or view all buildings using the sidebar.
4. **Check for unusual values** – The dashboard compares readings with configured prototype thresholds.
5. **Present insights** – Charts, alerts, rankings, and rule-based recommendations make the results easier to interpret.
6. **Export the data** – Download the displayed measurement records in CSV format for further analysis.

### Electrical parameters represented

| Parameter | Meaning in the dashboard |
| --- | --- |
| **Voltage (V)** | Electrical potential difference measured by the simulated meter. |
| **Current (A)** | Simulated current drawn by the building. |
| **Active power (kW)** | The rate at which electrical energy is being used to perform useful work. |
| **Power factor** | A measure of how effectively electrical power is being used. |
| **Frequency (Hz)** | The simulated AC supply frequency. |
| **THD (%)** | Total harmonic distortion, used here as an indicator for waveform distortion. |

For the simulated single-phase readings, active power is calculated using:

\[
P = \frac{V \times I \times PF}{1000}
\]

where (V) is voltage, (I) is current, and (PF) is power factor.

---

## 🚦 Prototype Alert Thresholds

The app uses the following illustrative limits to demonstrate how abnormal readings can be flagged:

| Parameter | Alert condition |
| --- | --- |
| Voltage | Below **207 V** or above **253 V** |
| Power factor | Below **0.85** |
| Frequency | Below **49.5 Hz** or above **50.5 Hz** |
| THD | Above **5%** |

The simulated data also introduces a few intentional abnormal readings so that the alert and recommendation sections can be demonstrated.

**Please note:** These values are prototype settings, not a substitute for applicable electrical standards, site-specific limits, or a qualified engineering assessment.

---

## 🧰 Built With

- **Python** – Core programming language
- **Streamlit** – Interactive web dashboard
- **Pandas** – Data organisation and analysis
- **NumPy** – Simulated numerical readings and calculations
- **Plotly Express** – Interactive charts
- **streamlit-autorefresh** – Periodic dashboard refresh

---

## 🚀 Run It on Your Computer

### 1. Make sure Python is installed

Use Python 3.9 or newer.

### 2. Clone this repository

Open a terminal and run:

```bash
git clone https://github.com/shreyaksme26-ai/campus_power_08.git
cd campus_power_08
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Launch the dashboard

```bash
streamlit run app.py
```

Streamlit will provide a local address in the terminal. Open that address in your browser to explore Campus Power IQ.

---

## 📁 Project Structure

```text
campus_power_08/
│
├── app.py              # Main Streamlit dashboard
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 🔭 Possible Future Improvements

The current project is a foundation that can be extended. Some possible next steps are:

- Connect real meters or a trusted data source instead of generating simulated readings.
- Store historical readings so users can compare different days and weeks.
- Add configurable thresholds for individual buildings.
- Improve load forecasting with historical data and a tested forecasting method.
- Add downloadable summaries and longer-term energy reports.
- Include user roles and a more complete monitoring workflow.
- Validate calculations, thresholds, and recommendations with qualified electrical engineering guidance before any real-world deployment.

---

## ⚠️ Important Disclaimer

**Campus Power IQ is an educational / hackathon prototype.** All electrical measurements are simulated; the dashboard does not connect to live campus meters. Its thresholds, rankings, forecasts, and recommendations are illustrative and rule-based. The savings calculator provides an estimate based on the values entered and assumptions shown in the app.

Do not use this prototype for real-world electrical protection, operational decisions, or safety-critical monitoring without proper engineering validation and a suitable certified system.

---

## 💡 The Goal

Make campus electricity data easier to see, understand, and act on.

**Campus Power IQ — Monitor smarter. Understand better. Use energy thoughtfully.** ⚡
