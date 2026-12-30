"""Local image generation with Stable Diffusion 1.5 (no API key, no quota)."""
import torch
from diffusers import StableDiffusionPipeline

MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"


def load_pipeline():
    # Use the NVIDIA GPU if PyTorch can see one, otherwise the CPU (much slower)
    use_gpu = torch.cuda.is_available()
    print(f"Loading {MODEL_ID} on {'GPU' if use_gpu else 'CPU'}...")
    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16 if use_gpu else torch.float32,
    )
    pipe = pipe.to("cuda" if use_gpu else "cpu")
    pipe.enable_attention_slicing()  # lowers memory use
    return pipe


def generate_image(pipe, prompt: str, path: str) -> None:
    image = pipe(prompt, num_inference_steps=25, width=512, height=512).images[0]
    image.save(path)