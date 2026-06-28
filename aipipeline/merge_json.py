import json
from datetime import datetime


def merge_json(files, output_file):

    events = []

    for file in files:

        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        timestamp = None

        # Case 1
        if "timestamp" in data:
            timestamp = data["timestamp"]

        # Case 2
        elif "generated_at" in data:
            timestamp = data["generated_at"]

        # Case 3
        elif "event" in data and isinstance(data["event"], dict):
            timestamp = data["event"].get("timestamp")

        print(f"{file} -> {timestamp}")

        if timestamp is None:
            raise ValueError(f"No timestamp found in {file}")

        events.append((timestamp, data))

    events.sort(
        key=lambda x: datetime.strptime(
            x[0],
            "%Y-%m-%d %H:%M:%S"
        )
    )

    merged = {
        "merged_events": [data for _, data in events]
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(
            merged,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("✅ merged_events.json created")

    return merged


if __name__ == "__main__":

    files = [
        "audio_output.json",
        "event_output.json",
        "image_output.json"
    ]

    merge_json(
        files,
        "merged_events.json"
    )