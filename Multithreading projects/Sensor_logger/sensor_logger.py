import threading
import time
import random


class Sensor:
    """
    A class representing a sensor that generates random readings based on a Gaussian distribution.
    """
    def __init__(self, name, mean, deviation, unit):
        """
        Initialize a sensor with a name, mean, deviation, and unit.
        """
        self.name = name
        self.mean = mean
        self.deviation = deviation
        self.unit = unit
        self.current_value = None

    def read(self):
        """
        Read a value from the sensor.
        """
        value = random.gauss(self.mean, self.deviation)
        time.sleep(random.uniform(0, 3))  # Simulate sensor reading delay

        self.current_value = round(value,2)
        return self.current_value

# Create simulated sensors
temperature = Sensor("Temperature", 23, 1.5, "C")
humidity = Sensor("Humidity", 50, 5, "%")
pressure = Sensor("Pressure", 1013, 2, "hPa")


print("printing sensors data before multi-threading")
start_time_ = time.time()
for _ in range(0,5):
    print(f"Simulated Sensors:")
    print(f"Temperature: {temperature.read()} {temperature.unit}")
    print(f"Humidity: {humidity.read()} {humidity.unit}")
    print(f"Pressure: {pressure.read()} {pressure.unit}")
    print("")
end_time_ = time.time()


print("printing simulated sensor data after multi-threading")
start_time = time.time()
for _ in range(0,5):
    #simpulated sensor data with multi-threading
    print(f"Simulated Sensors (with multithreading):")

    temp_thread      = threading.Thread(target=temperature.read)
    humidity_thread  = threading.Thread(target=humidity.read)
    pressure_thread  = threading.Thread(target=pressure.read)

    #start the threads
    temp_thread.start()
    humidity_thread.start()
    pressure_thread.start()

    #join the threads
    temp_thread.join()
    humidity_thread.join()
    pressure_thread.join()
    print(f"Temperature: {temperature.current_value} {temperature.unit}")
    print(f"Humidity: {humidity.current_value} {humidity.unit}")
    print(f"Pressure: {pressure.current_value} {pressure.unit} \n")
end_time = time.time()

print(f"Time taken without multi-threading: {end_time_ - start_time_:.2f} seconds")
print(f"Time taken with multi-threading: {end_time - start_time:.2f} seconds")