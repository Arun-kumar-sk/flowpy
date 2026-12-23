# import gradio as gr
# from PIL import Image
# import google.generativeai as genai
# import io

# # 🔑 Replace with your Gemini API key
# genai.configure(api_key="AIzaSyC2ww9rF-nkjiBfwJ3pnCKqFg_n9q2O4mQ")

# # Load Gemini Vision model
# model = genai.GenerativeModel('models/gemini-1.5-flash')

# # 🧠 Function to process doodle + prompt
# def generate_art_description(image, prompt):
#     if image is None or prompt.strip() == "":
#         return "Please upload an image and enter a prompt."

#     # Generate Gemini response using prompt + image
#     try:
#         response = model.generate_content([prompt, image])
#         return response.text
#     except Exception as e:
#         return f"Error: {str(e)}"

# # 🎨 Gradio Interface
# interface = gr.Interface(
#     fn=generate_art_description,
#     inputs=[
#         gr.Image(type="pil", label="Upload your doodle"),
#         gr.Textbox(lines=2, placeholder="Describe your doodle (e.g., A dragon flying over mountains)", label="Your Prompt")
#     ],
#     outputs=gr.Textbox(label="Gemini's Enhanced Interpretation / Description"),
#     title="🖌️ AI Artwork Generator from Doodle (Gemini-powered)",
#     description="Upload a doodle and describe it. Gemini Vision will interpret and enhance it into artistic language."
# )

# interface.launch()





import gradio as gr
from PIL import Image
import google.generativeai as genai
import requests
import io

# Your Gemini API key
genai.configure(api_key="AIzaSyC2ww9rF-nkjiBfwJ3pnCKqFg_n9q2O4mQ")
model = genai.GenerativeModel('models/gemini-2.0-flash')

# Stability AI free API key (from your PDF)
STABILITY_KEY = "sk-2rJyBuR7AwTGIOdga4BoKhRYmKYhZiYmJeydf3SwiyOmLQzY"

# Function to process doodle + prompt
def generate_art(doodle, prompt):
    if not doodle or not prompt:
        return None, "Upload a doodle and enter a prompt."

    # Step 1: Gemini interprets image + prompt
    gemini_response = model.generate_content([prompt, doodle])
    enhanced_prompt = gemini_response.text.strip()

    # Step 2: Send prompt to Stability AI (SDXL)
    response = requests.post(
        "https://api.stability.ai/v2beta/stable-image/generate/sd3",
        headers={
            "Authorization": f"Bearer {STABILITY_KEY}",
            "Accept": "image/*"
        },
        files={"none": ''},
        data={
            "prompt": enhanced_prompt,
            "output_format": "jpeg"
        }
    )

    if response.status_code != 200:
        return None, "Image generation failed."

    # Return generated image
    final_image = Image.open(io.BytesIO(response.content))
    return final_image, enhanced_prompt

# Gradio UI
gr.Interface(
    fn=generate_art,
    inputs=[
        gr.Image(type="pil", label="Upload Doodle"),
        gr.Textbox(label="Describe Your Doodle")
    ],
    outputs=[
        gr.Image(label="Generated Artwork"),
        gr.Textbox(label="Enhanced Prompt (from Gemini)")
    ],
    title="🎨 Doodle to AI Artwork (Gemini + Stability)",
    description="Upload your doodle + describe it. Gemini interprets it and Stability AI paints it!"
).launch()
