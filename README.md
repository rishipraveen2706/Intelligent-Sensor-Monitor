# Intelligent Sensor Monitoring System

## Overview

A Python-based intelligent sensor monitoring system that
processes distance readings, calculates a moving average,
classifies distance levels, and logs sensor data into a CSV file.

## Features

- Sensor reading validation
- Negative and invalid reading rejection
- Moving average calculation
- Distance-based decision classification
- Automatic CSV data logging
- Timestamp for each valid reading

## Working Logic

The system processes distance readings and makes decisions:

| Distance | Decision |
|---|---|
| 0–30 cm | STOP |
| Above 30–50 cm | SLOW DOWN |
| Above 50 cm | MOVE |

A moving average of the latest three valid readings is
calculated to help smooth sensor fluctuations.

## Technologies Used

- Python
- CSV
- Git
- GitHub

## Project Structure

```text
Day_05_Intelligent_Sensor_Monitor/
│
├── intelligent_sensor.py
├── sensor_log.csv
└── README.md
