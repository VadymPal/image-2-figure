import time
from google import genai
from google.genai import types
import os

GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

client = genai.Client(
    api_key=GOOGLE_API_KEY,
)

prompt = "Two hands gently pick up the figure in the frame and rotate it slightly for inspection. The model on the computer screen and the model printed on the packaging box remain stationary, while all other background elements stay unchanged"
imagen = client.models.generate_images(
    model="imagen-3.0-generate-002",
    prompt=prompt,
)
def create_video(video_name:str, input_image:str):
    operation = client.models.generate_videos(
        model="veo-3.0-generate-preview",
        prompt=prompt,
        image=types.Image.from_file(location=input_image),
    )

    # Poll the operation status until the video is ready.
    while not operation.done:
        print("Waiting for video generation to complete...")
        time.sleep(10)
        operation = client.operations.get(operation)

    # Download the video.
    video = operation.response.generated_videos[0]
    client.files.download(file=video.video)
    video.video.save(f"{video_name}.mp4")
    return f"{video_name}.mp4"