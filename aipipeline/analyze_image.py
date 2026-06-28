from transformers import AutoProcessor, AutoModelForCausalLM
from PIL import Image
from aipipeline.analyze_text import extract_event
import json

model = AutoModelForCausalLM.from_pretrained(
    "microsoft/Florence-2-base",
    trust_remote_code=True
)

processor = AutoProcessor.from_pretrained(
    "microsoft/Florence-2-base",
    trust_remote_code=True
)


def analyze_image(image_path, output_file):

    image = Image.open(image_path)

    prompt = "<DETAILED_CAPTION>"

    inputs = processor(
        text=prompt,
        images=image,
        return_tensors="pt"
    )

    generated_ids = model.generate(
        input_ids=inputs["input_ids"],
        pixel_values=inputs["pixel_values"],
        max_new_tokens=200
    )

    caption = processor.batch_decode(
        generated_ids,
        skip_special_tokens=True
    )[0]

    event = extract_event(caption)

    result = {
        "type": "image_event",
        "caption": caption,
        "event": event
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    print("✅ image_output.json created")

    return result


if __name__ == "__main__":

    analyze_image(
        "input_image.jpg",
        "image_output.json"
    )