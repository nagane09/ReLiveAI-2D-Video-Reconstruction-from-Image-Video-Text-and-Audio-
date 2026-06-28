import spacy
import json
from datetime import datetime

nlp = spacy.load("en_core_web_sm")


def extract_event(text):

    doc = nlp(text)

    subject = None
    action = None
    location = None
    time = None

    for token in doc:

        if token.dep_ in ("nsubj", "nsubjpass"):
            subject = token.text

        if token.pos_ == "VERB" and action is None:
            action = token.lemma_

    for ent in doc.ents:

        if ent.label_ in ["GPE", "LOC", "FAC"]:
            location = ent.text

        if ent.label_ in ["TIME", "DATE"]:
            time = ent.text

    event_json = {
        "scene_id": 1,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "original_text": text,
        "event": {
            "subject": subject,
            "action": action,
            "location": location,
            "time": time
        }
    }

    return event_json


def analyze_text(input_file, output_file):

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    result = extract_event(text)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    print("✅ event_output.json created")

    return result


if __name__ == "__main__":

    analyze_text(
        "input_text.txt",
        "event_output.json"
    )