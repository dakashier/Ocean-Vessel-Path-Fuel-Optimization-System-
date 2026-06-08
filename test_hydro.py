from hydro_safety import calculate_beaufort_scale, evaluate_route_safety


def test_calm_sea_scenario():
    print("=" * 55)
    print("TEST 1: Calm Sea Scenario")
    print("=" * 55)
    data = {
        "wave_height_meters": 1.0,
        "wind_speed_knots": 10.0,
        "ocean_current_speed_knots": 0.5,
        "vessel_deadweight_tons": 80000,
    }
    result = evaluate_route_safety(data)
    print(f"Input : {data}")
    print(f"Result: {result}")
    assert result == [], f"Expected [], got {result}"
    print("PASSED: No alerts for calm conditions.\n")


def test_extreme_storm_scenario():
    print("=" * 55)
    print("TEST 2: Extreme Storm Scenario (All Four Alerts)")
    print("=" * 55)
    data = {
        "wave_height_meters": 7.0,
        "wind_speed_knots": 50.0,
        "ocean_current_speed_knots": -3.5,
        "vessel_deadweight_tons": 30000,
    }
    result = evaluate_route_safety(data)
    print(f"Input : {data}")
    print("Alerts triggered:")
    for msg in result:
        print(f"  - {msg}")

    assert any("Structural Hull Strain Risk" in m for m in result), "Missing: Structural Hull Strain Risk"
    assert any("Bow Slamming Alert" in m for m in result), "Missing: Bow Slamming Alert"
    assert any("Severe Wind Drift Alert" in m for m in result), "Missing: Severe Wind Drift Alert"
    assert any("Heavy Head-Current" in m for m in result), "Missing: Heavy Head-Current"
    assert len(result) == 4, f"Expected 4 alerts, got {len(result)}"
    print("PASSED: All four alerts triggered correctly.\n")


def test_beaufort_scale():
    print("=" * 55)
    print("TEST 3: Beaufort Scale Function")
    print("=" * 55)
    cases = [
        (0.0, 1),
        (2.0, 2),
        (5.0, 3),
        (8.0, 4),
        (13.0, 5),
        (18.0, 6),
        (24.0, 7),
        (30.0, 8),
        (37.0, 9),
        (44.0, 10),
        (52.0, 11),
        (65.0, 12),
    ]
    for speed, expected_force in cases:
        result = calculate_beaufort_scale(speed)
        assert result == expected_force, f"Wind {speed} kts: expected Beaufort {expected_force}, got {result}"
        print(f"  Wind {speed:5.1f} kts -> Beaufort Force {result}  [OK]")
    print("PASSED: Beaufort Scale values correct.\n")


def test_negative_wave_height_raises():
    print("=" * 55)
    print("TEST 4: ValueError for Negative Wave Height")
    print("=" * 55)
    data = {
        "wave_height_meters": -1.0,
        "wind_speed_knots": 10.0,
        "ocean_current_speed_knots": 0.0,
        "vessel_deadweight_tons": 80000,
    }
    try:
        evaluate_route_safety(data)
        assert False, "Expected ValueError was not raised."
    except ValueError as e:
        print(f"  Caught ValueError: {e}")
        print("PASSED: ValueError raised for negative wave height.\n")


def test_negative_wind_speed_raises():
    print("=" * 55)
    print("TEST 5: ValueError for Negative Wind Speed")
    print("=" * 55)
    data = {
        "wave_height_meters": 1.0,
        "wind_speed_knots": -5.0,
        "ocean_current_speed_knots": 0.0,
        "vessel_deadweight_tons": 80000,
    }
    try:
        evaluate_route_safety(data)
        assert False, "Expected ValueError was not raised."
    except ValueError as e:
        print(f"  Caught ValueError: {e}")
        print("PASSED: ValueError raised for negative wind speed.\n")


if __name__ == "__main__":
    test_calm_sea_scenario()
    test_extreme_storm_scenario()
    test_beaufort_scale()
    test_negative_wave_height_raises()
    test_negative_wind_speed_raises()
    print("=" * 55)
    print("ALL TESTS PASSED SUCCESSFULLY.")
    print("=" * 55)