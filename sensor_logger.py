import random
import time
from concurrent.futures import ThreadPoolExecutor


class Sensor:
    """Generate random readings to simulate a sensor."""

    def __init__(self, name, mean, deviation, unit):
        self.name = name
        self.mean = mean
        self.deviation = deviation
        self.unit = unit

    def read(self):
        """Return a simulated reading after a random delay."""
        value = random.gauss(self.mean, self.deviation)
        time.sleep(random.uniform(0, 3))
        return round(value, 2)


def main():
    sensors = [
        Sensor("Temperature", 23, 1.5, "C"),
        Sensor("Humidity", 50, 5, "%"),
        Sensor("Pressure", 1013, 2, "hPa"),
    ]

    print("Sensor readings collected with multiple threads:")
    for batch in range(1, 6):
        with ThreadPoolExecutor(max_workers=len(sensors)) as executor:
            futures = {
                sensor.name: executor.submit(sensor.read)
                for sensor in sensors
            }
            readings = {
                sensor.name: futures[sensor.name].result()
                for sensor in sensors
            }

        print(f"\nReading batch {batch}:")
        for sensor in sensors:
            print(f"{sensor.name}: {readings[sensor.name]} {sensor.unit}")


if __name__ == "__main__":
    main()
