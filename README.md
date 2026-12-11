# Campus Power IQ ⚡

A Streamlit-based prototype for campus power-quality monitoring and load intelligence.

## Features

- Simulated hourly electrical readings for four campus buildings
- Campus energy overview and building-wise power analysis
- Building consumption ranking
- Illustrative energy-shifting savings calculator
- Rule-based recommendations for voltage, power factor, harmonics, frequency, and peak demand
- Hourly load and voltage charts
- Power-quality alerts
- Basic next-hour load estimate
- Electrical measurement table and CSV report download

## Setup

1. Install Python 3.9 or newer.
2. Clone this repository:

   ```bash
   git clone https://github.com/shreyaksme26-ai/campus_power_08.git
   cd campus_power_08
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the dashboard:

   ```bash
   streamlit run app.py
   ```

## Important note

This is a hackathon/learning prototype. Electrical readings are simulated, and thresholds and recommendations are illustrative. Do not use this prototype as a substitute for a validated electrical monitoring or protection system.
