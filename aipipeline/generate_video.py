import json
import os
import torch

from diffusers import AnimateDiffPipeline
from diffusers import MotionAdapter
from diffusers import DDIMScheduler
from diffusers.utils import export_to_video

from moviepy.editor import *


adapter = MotionAdapter.from_pretrained(
    "guoyww/animatediff-motion-adapter-v1-5-2",
    torch_dtype=torch.float16
)

animate_pipe = AnimateDiffPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    motion_adapter=adapter,
    torch_dtype=torch.float16
)

animate_pipe.scheduler = DDIMScheduler.from_config(
    animate_pipe.scheduler.config
)

animate_pipe.to("cuda")


def generate_video(prompt_file):

    with open(prompt_file, "r") as f:
        scene_prompts = json.load(f)

    os.makedirs(
    "backend/outputs/videos",
    exist_ok=True
)

    for i, prompt in enumerate(scene_prompts):

        video = animate_pipe(

            prompt=prompt,

            num_frames=16,

            guidance_scale=7.5

        )

        frames = video.frames[0]

        export_to_video(
    frames,
    f"backend/outputs/videos/scene_{i+1}.mp4",
    fps=8
)

        print("Animated Scene", i + 1)

    clips = []

    for i in range(len(scene_prompts)):

        clips.append(

            VideoFileClip(
    f"backend/outputs/videos/scene_{i+1}.mp4"
)

        )

    final = concatenate_videoclips(clips)

    final.write_videofile(

        "backend/outputs/final_video.mp4",

        fps=24

    )

    print("✅ Final video created")


if __name__ == "__main__":

    generate_video(
        "scene_prompts.json"
    )