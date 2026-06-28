import json
import os
import torch
from diffusers import StableDiffusionPipeline


pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
)

pipe = pipe.to("cuda")


def generate_images(prompt_file):

    with open(prompt_file, "r") as f:
        scene_prompts = json.load(f)

    os.makedirs(
    "backend/outputs/scene_images",
    exist_ok=True
)

    for i, prompt in enumerate(scene_prompts):

        print("Generating Scene", i + 1)

        image = pipe(
            prompt,
            height=512,
            width=512,
            num_inference_steps=25
        ).images[0]

        image.save(
    f"backend/outputs/scene_images/scene_{i+1}.png"
)

        print("✅ Created Scene", i + 1)


if __name__ == "__main__":

    generate_images(
        "scene_prompts.json"
    )