import whisper
import json
from datetime import datetime
from aipipeline.analyze_text import extract_event

model = whisper.load_model("base")


def analyze_audio(audio_path, output_file):

    result = model.transcribe(audio_path)

    scene_events = []

    for idx, segment in enumerate(result["segments"], start=1):

        text = segment["text"].strip()

        event = extract_event(text)

        scene_events.append({
            "scene_id": idx,
            "start_time": round(segment["start"], 2),
            "end_time": round(segment["end"], 2),
            "text": text,
            "event": event
        })

    final_output = {
        "type": "audio_event",
        "audio_file": audio_path,
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_scenes": len(scene_events),
        "scenes": scene_events
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=4)

    print("✅ Saved audio_output.json")

    return final_output


if __name__ == "__main__":

    analyze_audio(
        "input_audio.mp3",
        "audio_output.json"
    )