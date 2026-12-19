import csv
import json
from pathlib import Path


class DataLoader:

    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"

    @staticmethod
    def load_csv_requests(file_path):
        path = DataLoader.BASE_DIR / file_path

        requests = []

        with open(path, "r", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames or "request" not in reader.fieldnames:
                raise ValueError("CSV file must contain a 'request' column.")

            for row in reader:
                requests.append(int(row["request"]))

        return requests

    @staticmethod
    def load_json_config(file_path):
        path = DataLoader.BASE_DIR / file_path

        with open(path, "r") as file:
            data = json.load(file)

        required_fields = [
            "head",
            "disk_size",
            "direction",
            "requests"
        ]

        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")

        if not isinstance(data["requests"], list):
            raise ValueError("'requests' must be a list.")

        return data