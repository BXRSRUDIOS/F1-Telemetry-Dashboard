import tif1


def main() -> None:
    session = tif1.get_session(2024, "Italian Grand Prix", "Q")
    fastest_laps = session.get_fastest_laps(by_driver=True)
    top_five = fastest_laps.sort_values("LapTimeSeconds").head(5)

    print("Fastest qualifying laps - 2024 Italian Grand Prix")
    print(top_five[["Driver", "LapNumber", "LapTimeSeconds"]].to_string(index=False))

    telemetry = session.get_fastest_lap_tel()
    print("\nTelemetry from the overall fastest lap")
    print(
        telemetry[["Time", "Speed", "Throttle", "Brake", "nGear"]]
        .head(8)
        .to_string(index=False)
    )
    print(f"\nPeak speed: {telemetry['Speed'].max():.0f} km/h")


if __name__ == "__main__":
    main()