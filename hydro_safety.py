import math


def calculate_beaufort_scale(wind_speed: float) -> int:
    """
    Convert wind speed in knots to the Beaufort Scale (1-12).

    Args:
        wind_speed: Wind speed in knots (must be non-negative).

    Returns:
        Integer Beaufort force (1-12).

    Raises:
        ValueError: If wind_speed is negative.
    """
    if wind_speed < 0:
        raise ValueError("wind_speed_knots must be non-negative.")

    thresholds = [1, 3, 6, 10, 16, 21, 27, 33, 40, 47, 55, 63]
    for force, threshold in enumerate(thresholds, start=1):
        if wind_speed < threshold:
            return force
    return 12


def _check_structural_hull_strain(wave_height_meters: float) -> bool:
    """
    Check for Structural Hull Strain Risk.

    Args:
        wave_height_meters: Wave height in meters.

    Returns:
        True if risk is present, False otherwise.
    """
    return wave_height_meters > 5.5


def _check_bow_slamming(vessel_deadweight_tons: float, wave_height_meters: float) -> bool:
    """
    Check for Bow Slamming Alert.

    Args:
        vessel_deadweight_tons: Vessel deadweight in tons.
        wave_height_meters: Wave height in meters.

    Returns:
        True if alert is triggered, False otherwise.
    """
    return vessel_deadweight_tons < 45000 and wave_height_meters > 3.5


def _check_severe_wind_drift(wind_speed_knots: float) -> bool:
    """
    Check for Severe Wind Drift Alert.

    Args:
        wind_speed_knots: Wind speed in knots.

    Returns:
        True if alert is triggered, False otherwise.
    """
    return wind_speed_knots > 35.0


def _check_heavy_head_current(ocean_current_speed_knots: float) -> bool:
    """
    Check for Heavy Head-Current condition.

    Args:
        ocean_current_speed_knots: Ocean current speed in knots (negative = head current).

    Returns:
        True if condition is present, False otherwise.
    """
    return ocean_current_speed_knots < -2.0


def _generate_alert_messages(alert_flags: dict) -> list:
    """
    Convert alert flags into professional human-readable maritime warning messages.

    Args:
        alert_flags: Dictionary mapping alert names to boolean values.

    Returns:
        List of professional alert message strings.
    """
    alert_text_map = {
        "Structural Hull Strain Risk": "Structural Hull Strain Risk detected due to extreme wave conditions.",
        "Bow Slamming Alert": "Bow Slamming Alert triggered for lightweight vessel operating in elevated seas.",
        "Severe Wind Drift Alert": "Severe Wind Drift Alert triggered due to hazardous wind speeds.",
        "Heavy Head-Current": "Heavy Head-Current detected along the projected route.",
    }

    messages = []
    for alert_name, is_triggered in alert_flags.items():
        if is_triggered:
            messages.append(alert_text_map[alert_name])
    return messages


def evaluate_route_safety(data_dict: dict) -> list:
    """
    Evaluate maritime route safety based on environmental and vessel parameters.

    Accepts a dictionary of voyage conditions and returns a list of professional
    alert messages for any detected risks. Returns an empty list for calm, safe conditions.

    Args:
        data_dict: Dictionary containing the following keys:
            - wave_height_meters (float): Wave height in meters.
            - wind_speed_knots (float): Wind speed in knots.
            - ocean_current_speed_knots (float): Ocean current speed in knots
              (negative values indicate head current).
            - vessel_deadweight_tons (float): Vessel deadweight tonnage.

    Returns:
        List of alert message strings. Empty list if no risks detected.

    Raises:
        ValueError: If wave_height_meters or wind_speed_knots are negative.
    """
    wave_height_meters: float = data_dict["wave_height_meters"]
    wind_speed_knots: float = data_dict["wind_speed_knots"]
    ocean_current_speed_knots: float = data_dict["ocean_current_speed_knots"]
    vessel_deadweight_tons: float = data_dict["vessel_deadweight_tons"]

    if wave_height_meters < 0:
        raise ValueError("wave_height_meters must be non-negative.")
    if wind_speed_knots < 0:
        raise ValueError("wind_speed_knots must be non-negative.")

    beaufort_force: int = calculate_beaufort_scale(wind_speed_knots)

    alert_flags = {
        "Structural Hull Strain Risk": _check_structural_hull_strain(wave_height_meters),
        "Bow Slamming Alert": _check_bow_slamming(vessel_deadweight_tons, wave_height_meters),
        "Severe Wind Drift Alert": _check_severe_wind_drift(wind_speed_knots),
        "Heavy Head-Current": _check_heavy_head_current(ocean_current_speed_knots),
    }

    return _generate_alert_messages(alert_flags)