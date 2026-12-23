# import google.generativeai as genai
# from gtts import gTTS
# from IPython.display import Audio, display
# import PIL.Image
# import gradio as gr

# # Configure the Gemini API
# genai.configure(api_key="AIzaSyC2ww9rF-nkjiBfwJ3pnCKqFg_n9q2O4mQ")
# model = genai.GenerativeModel("gemini-1.5-flash")

# prompt = """
# You are a professional interior designer. I have uploaded a photo of a room. Based on the photo, please suggest some creative and modern interior design ideas.

# Please include:
# - How to arrange the furniture better
# - Which wall colors or textures would look good
# - Ways to improve lighting
# - What kind of decorations (like paintings, indoor plants, etc.) can be added
# - Tips to use the space more efficiently

# Make the suggestions realistic, modern, and budget-friendly.
# """

# # Function to generate design suggestions
# def generate_design(image: PIL.Image.Image):
#     print("Generating design ideas from image...")

#     # Convert the PIL image to Gemini-compatible format
#     image_data = genai.upload_image(image)

#     # Pass prompt + image to Gemini
#     response = model.generate_content([prompt, image_data])
#     design_ideas = response.text.replace("*", "")

#     # Text-to-Speech
#     tts = gTTS(text=design_ideas, lang='en')
#     audio_path = "design_audio.mp3"
#     tts.save(audio_path)

#     return design_ideas, audio_path

# # Gradio UI
# iface = gr.Interface(
#     fn=generate_design,
#     inputs=gr.Image(type="pil", label="Upload a room image"),
#     outputs=[
#         gr.Textbox(label="Interior Design Suggestions"),
#         gr.Audio(label="Audio Output", autoplay=True)
#     ],
#     title="AI Interior Design Assistant",
#     description="Upload an image of a room to get modern, budget-friendly interior design suggestions from an AI designer."
# )

# iface.launch()


import google.generativeai as genai
from gtts import gTTS
import PIL.Image
import gradio as gr
import os

# Configure Gemini API
genai.configure(api_key="AIzaSyC2ww9rF-nkjiBfwJ3pnCKqFg_n9q2O4mQ")  # Replace with your API key
model = genai.GenerativeModel("gemini-1.5-flash")

prompt = """
You are a professional interior designer. I have uploaded a photo of a room. Based on the photo, please suggest some creative and modern interior design ideas.

Please include:
- How to arrange the furniture better
- Which wall colors or textures would look good
- Ways to improve lighting
- What kind of decorations (like paintings, indoor plants, etc.) can be added
- Tips to use the space more efficiently

Make the suggestions realistic, modern, and budget-friendly.
"""

def generate_design(image: PIL.Image.Image):
    try:
        print("Generating design ideas from image...")

        # 1. Save uploaded PIL image temporarily
        temp_path = "temp_room.jpg"
        image.save(temp_path)

        # 2. Upload image file to Gemini
        uploaded_file = genai.upload_file(temp_path)

        # 3. Generate content with prompt + uploaded image
        response = model.generate_content([prompt, uploaded_file])
        design_ideas = response.text.strip().replace("*", "")

        # 4. Convert AI text to speech
        tts = gTTS(text=design_ideas, lang='en')
        audio_path = "design_audio.mp3"
        tts.save(audio_path)

        # 5. Return results
        return design_ideas, audio_path

    except Exception as e:
        print("❌ ERROR OCCURRED:", str(e))
        return f"Error: {str(e)}", None

# Gradio UI
iface = gr.Interface(
    fn=generate_design,
    inputs=gr.Image(type="pil", label="Upload a room image"),
    outputs=[
        gr.Textbox(label="Interior Design Suggestions"),
        gr.Audio(label="Audio Output", autoplay=True)
    ],
    title="AI Interior Design Assistant",
    description="Upload an image of a room to get modern, budget-friendly interior design suggestions from an AI designer."
)

iface.launch()
