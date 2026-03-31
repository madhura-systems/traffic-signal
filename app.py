import streamlit as st
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import pandas as pd

# Page config
st.set_page_config(page_title="Smart Traffic Control", layout="centered")

# Title
st.title("🚦 Smart Traffic Signal Control System")
st.markdown("### Using Fuzzy Logic (Soft Computing Project)")

# Sidebar Inputs
st.sidebar.header("Input Parameters")
traffic_input = st.sidebar.slider("Traffic Density (0-100)", 0, 100, 50)
waiting_input = st.sidebar.slider("Waiting Time (0-100 sec)", 0, 100, 50)

# Define Fuzzy Variables
traffic = ctrl.Antecedent(np.arange(0, 101, 1), 'traffic')
waiting = ctrl.Antecedent(np.arange(0, 101, 1), 'waiting')
green_time = ctrl.Consequent(np.arange(0, 61, 1), 'green_time')

# Membership Functions
traffic['low'] = fuzz.trimf(traffic.universe, [0, 0, 50])
traffic['medium'] = fuzz.trimf(traffic.universe, [0, 50, 100])
traffic['high'] = fuzz.trimf(traffic.universe, [50, 100, 100])

waiting['short'] = fuzz.trimf(waiting.universe, [0, 0, 50])
waiting['medium'] = fuzz.trimf(waiting.universe, [0, 50, 100])
waiting['long'] = fuzz.trimf(waiting.universe, [50, 100, 100])

green_time['short'] = fuzz.trimf(green_time.universe, [0, 0, 30])
green_time['medium'] = fuzz.trimf(green_time.universe, [10, 30, 50])
green_time['long'] = fuzz.trimf(green_time.universe, [30, 60, 60])

# Rules
rules = [
    ctrl.Rule(traffic['low'] & waiting['short'], green_time['short']),
    ctrl.Rule(traffic['low'] & waiting['medium'], green_time['short']),
    ctrl.Rule(traffic['low'] & waiting['long'], green_time['medium']),
    
    ctrl.Rule(traffic['medium'] & waiting['short'], green_time['short']),
    ctrl.Rule(traffic['medium'] & waiting['medium'], green_time['medium']),
    ctrl.Rule(traffic['medium'] & waiting['long'], green_time['long']),
    
    ctrl.Rule(traffic['high'] & waiting['short'], green_time['medium']),
    ctrl.Rule(traffic['high'] & waiting['medium'], green_time['long']),
    ctrl.Rule(traffic['high'] & waiting['long'], green_time['long']),
]

# Control System
system = ctrl.ControlSystem(rules)
sim = ctrl.ControlSystemSimulation(system)

# Compute Output
sim.input['traffic'] = traffic_input
sim.input['waiting'] = waiting_input
sim.compute()

result = sim.output['green_time']

# Display Output
st.subheader(f"⏱ Recommended Green Signal Time: {result:.2f} seconds")

# Interpretation
if result < 20:
    st.success("Low Traffic → Short Signal Duration")
elif result < 40:
    st.warning("Moderate Traffic → Medium Signal Duration")
else:
    st.error("Heavy Traffic → Long Signal Duration")

# Info
st.info("This system uses fuzzy logic to dynamically adjust signal timing based on real-time traffic conditions.")

# Comparison
st.subheader("📊 Comparison with Traditional System")
st.write("Traditional Signal Time: 30 seconds (fixed)")
st.write(f"Smart System Signal Time: {result:.2f} seconds (adaptive)")

# -------------------------------
# 🚦 4-WAY JUNCTION SIMULATION
# -------------------------------
st.subheader("🚦 4-Way Traffic Junction Simulation")

col1, col2 = st.columns(2)

with col1:
    north = st.slider("North Traffic", 0, 100, 40)
    south = st.slider("South Traffic", 0, 100, 60)

with col2:
    east = st.slider("East Traffic", 0, 100, 30)
    west = st.slider("West Traffic", 0, 100, 80)

max_road = max(north, south, east, west)

if max_road == north:
    st.success("Give Green Signal → NORTH")
elif max_road == south:
    st.success("Give Green Signal → SOUTH")
elif max_road == east:
    st.success("Give Green Signal → EAST")
else:
    st.success("Give Green Signal → WEST")

# -------------------------------
# 🚑 EMERGENCY OVERRIDE
# -------------------------------
st.subheader("🚑 Emergency Override")

emergency = st.checkbox("Emergency Vehicle Detected")

if emergency:
    st.error("🚨 PRIORITY GIVEN TO EMERGENCY VEHICLE 🚨")

# -------------------------------
# 📋 SAMPLE TABLE
# -------------------------------
st.subheader("📋 Sample Output Table")

data = {
    "Traffic": [20, 50, 90],
    "Waiting": [10, 50, 80],
    "Signal Time": ["Short", "Medium", "Long"]
}

df = pd.DataFrame(data)
st.table(df)

# -------------------------------
# 📈 MEMBERSHIP FUNCTION GRAPHS (FIXED)
# -------------------------------
st.subheader("📈 Membership Functions")

# Traffic Graph
fig1, ax1 = plt.subplots()
ax1.plot(traffic.universe, traffic['low'].mf, label='Low')
ax1.plot(traffic.universe, traffic['medium'].mf, label='Medium')
ax1.plot(traffic.universe, traffic['high'].mf, label='High')
ax1.set_title("Traffic Density Membership")
ax1.legend()
st.pyplot(fig1)

# Waiting Graph
fig2, ax2 = plt.subplots()
ax2.plot(waiting.universe, waiting['short'].mf, label='Short')
ax2.plot(waiting.universe, waiting['medium'].mf, label='Medium')
ax2.plot(waiting.universe, waiting['long'].mf, label='Long')
ax2.set_title("Waiting Time Membership")
ax2.legend()
st.pyplot(fig2)

# Green Time Graph
fig3, ax3 = plt.subplots()
ax3.plot(green_time.universe, green_time['short'].mf, label='Short')
ax3.plot(green_time.universe, green_time['medium'].mf, label='Medium')
ax3.plot(green_time.universe, green_time['long'].mf, label='Long')
ax3.set_title("Green Signal Time Membership")
ax3.legend()
st.pyplot(fig3)