# Multithreading Practice Projects

A small Python project for practicing multithreading with simulated sensor
readings.

## What it does

The program creates temperature, humidity, and pressure sensors. It reads them
concurrently with `ThreadPoolExecutor` and retrieves each reading from its
`Future` by calling `future.result()`.

## Run it

Requires Python 3.8 or newer. No third-party packages are needed.

```powershell
python sensor_logger.py
```

Each reading batch runs the sensor reads in parallel and prints the returned
values after all of them finish.

## Ideas for future projects

- Add timestamps to each sensor reading.
- Save readings to a CSV file.
- Handle sensor failures and retry unsuccessful reads.
- Let the user choose the number of readings and the delay.
- Add unit tests for the sensor and result collection.
- Compare threaded sensor reads with sequential reads.
