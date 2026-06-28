import json


def generate_scene_prompts(
        merged_json_path,
        output_file
):

    with open(merged_json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    scenes = data["merged_events"][0]["scenes"]

    scene_prompts = []

    print("Total scenes:", len(scenes))

    for s in scenes:

        scene_id = s["scene_id"]
        start = s["start_time"]
        end = s["end_time"]
        text = s["text"]

        prompt = f"""
2D cartoon animation,
Scene {scene_id}:
{text}

Style:
Indian story animation,
children cartoon style,
soft colors,
clean 2D illustration,
animated movie frame,
expressive characters,
school environment,
detailed background,
friendly visual storytelling,
high quality animation frame
"""

        scene_prompts.append(prompt)

        print(
            scene_id,
            start,
            end,
            text
        )

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(scene_prompts, f, indent=4)

    print("✅ Scene prompts created")

    return scene_prompts


if __name__ == "__main__":

    generate_scene_prompts(
        "merged_events.json",
        "scene_prompts.json"
    )