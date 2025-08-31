# Make Me 3D

A simple desktop app (Tkinter) that takes an input image, generates a photorealistic figure image using Google GenAI, and then creates a short video from that image using Veo. Outputs (generated image and video) are saved in a user-specified project folder.

## Features
- GUI built with Tkinter (no browser needed)
- Choose an input image file
- Specify a project name (used as an output folder)
- Generate an image with the Gemini image model
- Generate a video with the Veo model
- Progress logging inside the app

## Demo (workflow)
1. Enter a Project name (this will be a folder created in the repo directory).
2. Click "Choose Input Image" and select a local image file.
3. Click "Generate Image and Video". The app will:
   - Create the project folder
   - Call `generate_image.py` to create a new image
   - Call `veo_generator.py` to create a video from that image
   - Save outputs into the project folder as `generated_image.<ext>` and `generated_video.mp4`

## Requirements
- Python 3.10 or newer is recommended
- An environment with Tkinter available (most Python installations on Windows/macOS include it. On some Linux distros you may need to install `python3-tk` via your package manager.)
- A valid Google Generative AI API key with access to the used models

Install Python dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Configuration
Set your Google API key as an environment variable before running the app:

```bash
export GOOGLE_API_KEY="YOUR_API_KEY"   # macOS/Linux
# or PowerShell (Windows)
$env:GOOGLE_API_KEY="YOUR_API_KEY"
```

Optionally, during local development, you can store it in a `.env` file in the project root (requires `python-dotenv`, already included):

```
GOOGLE_API_KEY=YOUR_API_KEY
```

## Run the App

```bash
python app.py
```

## Project Layout
- `app.py` — Tkinter GUI entry point.
- `generate_image.py` — streams image generation with Google GenAI (Gemini image model) and saves the first returned image.
- `veo_generator.py` — generates a short video from an image using the Veo model and saves it as MP4.
- `<project_name>/generated_image.*` — output image per run.
- `<project_name>/generated_video.mp4` — output video per run.

## Notes on Models and Usage
- Image generation uses `gemini-2.5-flash-image-preview` with a predefined prompt.
- Video generation uses `veo-3.0-generate-preview` and feeds the generated image as input.
- API usage may incur costs and be subject to quota/rate limits. Make sure your account has access to these models and sufficient quota.

## Troubleshooting
- "GOOGLE_API_KEY is not set" in the app log: ensure the environment variable is exported or provided in `.env`.
- 400 INVALID_ARGUMENT about image bytes/mime type: the repository already encodes the image with bytes and mime type for Veo; verify your input file path exists and is readable.
- Tkinter not found on Linux: install your distro package (e.g., `sudo apt-get install python3-tk`).

## License
Specify your preferred license here (e.g., MIT). If you intend to open-source the project, add a `LICENSE` file accordingly.

## Disclaimer
This software calls third-party AI services. Review the respective Terms of Service and pricing before use.
