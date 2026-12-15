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

## Future improvements

- Add timestamps to each sensor reading.
- Save readings to a CSV file.
- Handle sensor failures and retry unsuccessful reads.
- Let the user choose the number of readings and the delay.
- Add unit tests for the sensor and result collection.
- Compare threaded sensor reads with sequential reads.

## Future multithreading project ideas

- **Concurrent website checker:** Check whether a list of websites is online at
  the same time and report each response time.
- **Parallel file search:** Search a folder of log files for a phrase, with
  separate threads handling different files.
- **Multithreaded image resizer:** Resize a batch of images concurrently and
  save the results to an output folder.
- **Download manager:** Download several files concurrently and show each
  download's progress and result.
- **Background task queue:** Put jobs in a queue and have a fixed number of
  worker threads process them safely.
- **Live sensor dashboard:** Collect simulated readings in worker threads while
  another part of the program displays the latest values.
