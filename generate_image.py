import mimetypes
import os
from google import genai
from google.genai import types

GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

PROMPT = """Use the nano-banana model to create a 1/7 scale commercialized figure of the character in the illustration, in a realistic style and environment. Place the figure on a computer desk, using a circular transparent acrylic base without any text. On the computer screen, display the Brush modeling process of the figure. Next to the computer screen, place a BANDAI-style toy packaging box printed with the original artwork."""


def save_binary_file(file_name, data):
    f = open(file_name, "wb")
    f.write(data)
    f.close()
    print(f"File saved to to: {file_name}")

def generate_image(
        custom_images: list[str],
        file_name: str = "ENTER_FILE_NAME_{file_index}",
):
    client = genai.Client(
        api_key=GOOGLE_API_KEY,
    )
    parts = [
        types.Part.from_text(text=PROMPT),
    ]
    if custom_images:
        for image in custom_images:
            with open(image, "rb") as image_file:
                parts.insert(0,
                             types.Part.from_bytes(
                                 mime_type="image/jpeg",
                                 data=image_file.read(),
                             ),
                             )
    model = "gemini-2.5-flash-image-preview"
    contents = [
        types.Content(
            role="user",
            parts=parts,
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_modalities=[
            "IMAGE",
            "TEXT",
        ],
    )

    file_index = 0
    for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
    ):
        if (
                chunk.candidates is None
                or chunk.candidates[0].content is None
                or chunk.candidates[0].content.parts is None
        ):
            continue
        if (
                chunk.candidates[0].content.parts[0].inline_data
                and chunk.candidates[0].content.parts[0].inline_data.data
        ):
            file_name = file_name.format(file_index=file_index)
            file_index += 1
            inline_data = chunk.candidates[0].content.parts[0].inline_data
            data_buffer = inline_data.data
            file_extension = mimetypes.guess_extension(inline_data.mime_type)
            save_binary_file(f"{file_name}{file_extension}", data_buffer)
            return f"{file_name}{file_extension}"
        else:
            print(chunk.text)