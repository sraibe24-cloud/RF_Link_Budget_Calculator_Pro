import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from calculations import (
    calculate_fspl,
    calculate_eirp,
    calculate_received_power,
)

st.set_page_config(
    page_title="RF Link Budget Calculator Pro",
    page_icon="📡",
    layout="wide",
)

st.title("📡 RF Link Budget Calculator Pro")
st.markdown(
    """
Professional software for analyzing RF communication links using
Free Space Path Loss (FSPL), Effective Isotropic Radiated Power (EIRP),
Received Power and Link Margin.
"""
)

st.sidebar.header("Input Parameters")

technology = st.sidebar.selectbox(
    "Communication Technology",
    [
        "Custom",
        "Wi-Fi (2.4 GHz)",
        "Wi-Fi (5 GHz)",
        "Bluetooth",
        "GSM 900",
        "LTE 1800",
        "LTE 2100",
        "5G 3500",
    ],
)

frequency_map = {
    "Wi-Fi (2.4 GHz)": 2400,
    "Wi-Fi (5 GHz)": 5200,
    "Bluetooth": 2400,
    "GSM 900": 900,
    "LTE 1800": 1800,
    "LTE 2100": 2100,
    "5G 3500": 3500,
}

tx_power = st.sidebar.number_input(
    "Transmit Power (dBm)",
    value=30.0,
)

frequency = st.sidebar.number_input(
    "Frequency (MHz)",
    value=float(frequency_map.get(technology, 2400)),
)

distance = st.sidebar.number_input(
    "Distance (km)",
    min_value=0.1,
    value=5.0,
)

tx_gain = st.sidebar.number_input(
    "Transmit Antenna Gain (dBi)",
    value=10.0,
)

rx_gain = st.sidebar.number_input(
    "Receiver Antenna Gain (dBi)",
    value=10.0,
)

tx_loss = st.sidebar.number_input(
    "Transmit Cable Loss (dB)",
    value=1.0,
)

rx_loss = st.sidebar.number_input(
    "Receiver Cable Loss (dB)",
    value=1.0,
)

receiver_sensitivity = st.sidebar.number_input(
    "Receiver Sensitivity (dBm)",
    value=-90.0,
)

calculate = st.sidebar.button("🚀 Calculate")

if calculate:

    fspl = calculate_fspl(frequency, distance)

    eirp = calculate_eirp(
        tx_power,
        tx_gain,
        tx_loss,
    )

    received_power = calculate_received_power(
        eirp,
        fspl,
        rx_gain,
        rx_loss,
    )

    link_margin = received_power - receiver_sensitivity

    st.subheader("Results")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("FSPL", f"{fspl:.2f} dB")
        st.caption("Free Space Path Loss")

    with col2:
        st.metric("EIRP", f"{eirp:.2f} dBm")
        st.caption("Effective Isotropic Radiated Power")

    with col3:
        st.metric("Received Power", f"{received_power:.2f} dBm")
        st.caption("Signal Power at Receiver")

    with col4:
        st.metric("Link Margin", f"{link_margin:.2f} dB")
        st.caption("Communication Reliability")

    st.markdown("---")

    st.subheader("📖 Parameter Information")

    with st.expander("📡 FSPL (Free Space Path Loss)"):
        st.markdown("""
**Full Form:** Free Space Path Loss

FSPL represents the attenuation of a radio signal as it propagates
through free space without obstacles.

**Formula**

FSPL = 32.44 + 20 log₁₀(Frequency) + 20 log₁₀(Distance)

where

• Frequency is in MHz

• Distance is in km
""")

    with st.expander("📡 EIRP (Effective Isotropic Radiated Power)"):
        st.markdown("""
**Full Form:** Effective Isotropic Radiated Power

EIRP is the effective RF power radiated by the transmitting antenna
after considering antenna gain and transmission losses.

**Formula**

EIRP = Transmit Power + Transmit Gain − Cable Loss
""")

    with st.expander("📡 Received Power"):
        st.markdown("""
**Full Form:** Received Signal Power

Represents the signal power available at the receiving antenna.

A higher (less negative) value indicates a stronger received signal.

**Formula**

Received Power = EIRP − FSPL + Receiver Gain − Receiver Cable Loss
""")

    with st.expander("📡 Link Margin"):
        st.markdown("""
**Full Form:** Link Margin

Represents the difference between the received power and
receiver sensitivity.

Positive Link Margin indicates a reliable communication link.

**Formula**

Link Margin = Received Power − Receiver Sensitivity
""")

    with st.expander("📡 Receiver Sensitivity"):
        st.markdown("""
**Full Form:** Receiver Sensitivity

Represents the minimum signal level required by the receiver
to correctly decode the received signal.

Typical Values

• Wi-Fi : -90 dBm

• Bluetooth : -92 dBm

• LTE : -100 dBm

• 5G : -95 to -105 dBm
""")

    st.markdown("---")

    st.subheader("📶 Signal Quality")

    if received_power >= -60:
        st.success("🟢 Excellent Signal")
        signal_status = "Excellent"
        recommendation = (
            "Suitable for HD Video Streaming, VoIP, IoT and high-speed wireless communication."
        )

    elif received_power >= -75:
        st.info("🟡 Good Signal")
        signal_status = "Good"
        recommendation = (
            "Reliable for most wireless communication applications."
        )

    elif received_power >= -90:
        st.warning("🟠 Weak Signal")
        signal_status = "Weak"
        recommendation = (
            "Communication is possible but improving antenna gain or transmit power is recommended."
        )

    else:
        st.error("🔴 Poor Signal")
        signal_status = "Poor"
        recommendation = (
        "Communication link is unreliable. Reduce communication distance or redesign the RF link."
    )

    st.markdown("---")
    st.subheader("📈 Received Power vs Distance")

    distance_values = np.linspace(1, 20, 100)

    received_power_values = []

    for d in distance_values:

        fspl_temp = calculate_fspl(
            frequency,
            d,
        )

        rp = calculate_received_power(
            eirp,
            fspl_temp,
            rx_gain,
            rx_loss,
        )

        received_power_values.append(rp)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        distance_values,
        received_power_values,
        linewidth=2.5,
        color="#1565C0",
        label="Received Power",
    )

    ax.scatter(
        distance,
        received_power,
        color="red",
        s=120,
        zorder=5,
        label="Current Operating Point",
    )

    ax.fill_between(
        distance_values,
        received_power_values,
        alpha=0.2,
    )

    ax.set_title(
        "Received Power vs Distance",
        fontsize=14,
        fontweight="bold",
    )

    ax.set_xlabel(
        "Distance (km)",
        fontsize=11,
    )

    ax.set_ylabel(
        "Received Power (dBm)",
        fontsize=11,
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.5,
    )

    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("---")

    st.subheader("📋 Engineering Analysis")

    st.markdown(f"""
| Parameter | Value |
|-----------|------:|
| Communication Technology | **{technology}** |
| Operating Frequency | **{frequency:.0f} MHz** |
| Communication Distance | **{distance:.2f} km** |
| Free Space Path Loss | **{fspl:.2f} dB** |
| Effective Isotropic Radiated Power | **{eirp:.2f} dBm** |
| Received Power | **{received_power:.2f} dBm** |
| Receiver Sensitivity | **{receiver_sensitivity:.2f} dBm** |
| Link Margin | **{link_margin:.2f} dB** |
| Signal Quality | **{signal_status}** |
""")

    st.success(
        f"Recommendation: {recommendation}"
    )

    st.info(
        "This analysis assumes ideal free-space propagation without additional environmental losses."
    )

    st.markdown("---")
    st.markdown("---")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        distance_values,
        received_power_values,
        linewidth=2.5,
        color="#1565C0",
        label="Received Power",
    )

    ax.scatter(
        distance,
        received_power,
        color="red",
        s=120,
        zorder=5,
        label="Current Operating Point",
    )

    ax.fill_between(
        distance_values,
        received_power_values,
        alpha=0.2,
    )

    ax.set_xlabel(
        "Distance (km)",
        fontsize=11,
    )

    ax.set_ylabel(
        "Received Power (dBm)",
        fontsize=11,
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.5,
    )

    ax.legend()

    st.pyplot(fig)
    plt.close(fig)

    st.markdown("---")

