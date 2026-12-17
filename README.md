# Multithreading and Multiprocessing Projects

A collection of small Python projects for learning and comparing concurrency techniques, including threads and processes.

## Repository layout

- [`Multithreading projects/`](Multithreading%20projects/README.md) — multithreading examples. The current project is [Sensor_logger](Multithreading%20projects/Sensor_logger/README.md), which compares sequential and threaded simulated sensor reads.
- [`Multiprocessing projects/`](Multiprocessing%20projects/README.md) — reserved for multiprocessing examples; no projects have been added yet.

## Getting started

Install Python 3.8 or newer. The current sensor logger uses only Python's standard library, so it needs no package installation.

From the repository root, run:

```powershell
python "Multithreading projects/Sensor_logger/sensor_logger.py"
```

The script performs five sequential batches and five threaded batches. Sensor delays are randomized, so output and run time vary from run to run.

## Adding a project

Place each example in the appropriate topic folder and add a project-level `README.md` with its purpose, requirements, and run command. Update that folder's README to include the new project.
