
import csv
from datetime import datetime
from pathlib import Path


# Function 1: Calculate moving average
def update_moving_average(window, new_reading, window_size=3):

    window.append(new_reading)

    if len(window) > window_size:
        window.pop(0)

    average = sum(window) / len(window)

    return average


# Function 2: Classify sensor distance
def classify_distance(distance_cm):
    


    if distance_cm <= 30:

        print("!!! WARNING: OBSTACLE DETECTED !!!")
        return "STOP"

    elif distance_cm <= 50:
        return "SLOW DOWN"

    else:
        return "MOVE"

# Function 3: Validate sensor reading
def parse_distance(raw_value):

    try:
        distance = float(raw_value)

        if distance < 0:
            return None

        return distance

    except ValueError:
        return None


# Function 4: Save sensor data into CSV
def log_reading(distance, average, decision):

    log_file = Path("sensor_log.csv")

    file_empty = (
        not log_file.exists()
        or log_file.stat().st_size == 0
    )

    with open(log_file, "a", newline="") as file:

        writer = csv.writer(file)

        # Write header only when the file is empty
        if file_empty:
            writer.writerow([
                "Timestamp",
                "Distance_cm",
                "Average_cm",
                "Decision"
            ])

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Save one sensor record
        writer.writerow([
            timestamp,
            distance,
            round(average, 2),
            decision
        ])


# Main program
def main():

    readings = []

    sensor_values = ["120", "118", "45", "abc", "20", "18", "90"]

    for raw_value in sensor_values:

        distance = parse_distance(raw_value)

        if distance is None:
            print("INVALID SENSOR READING")
            continue

        average = update_moving_average(readings, distance)

        decision = classify_distance(distance)

        # Save data into CSV
        log_reading(distance, average, decision)

        print(
            "Distance:", distance,
            "| Average:", round(average, 2),
            "| Decision:", decision
        )


# Start program
if __name__ == "__main__":
    main()
