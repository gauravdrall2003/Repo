import csv
from datetime import datetime
import os

class Logger:
    def __init__(self, filepath="detection_log.csv"):
        self.filepath = filepath
        self.header = ["Timestamp", "EAR", "MAR", "Blink Count", "Yawn Count", "Alert Count"]

        if not os.path.exists(self.filepath):
            with open(self.filepath, mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(self.header)

    def log(self, ear, mar, blink_count, yawn_count, alert_count):
        with open(self.filepath, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                round(ear, 3),
                round(mar, 3),
                blink_count,
                yawn_count,
                alert_count
            ])
