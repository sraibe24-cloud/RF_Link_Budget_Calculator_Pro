import math


def calculate_fspl(frequency_mhz, distance_km):
    return (
        32.44
        + 20 * math.log10(frequency_mhz)
        + 20 * math.log10(distance_km)
    )


def calculate_eirp(tx_power_dbm, tx_gain_dbi, tx_loss_db):
    return tx_power_dbm + tx_gain_dbi - tx_loss_db


def calculate_received_power(eirp_dbm, fspl_db, rx_gain_dbi, rx_loss_db):
    return eirp_dbm - fspl_db + rx_gain_dbi - rx_loss_db