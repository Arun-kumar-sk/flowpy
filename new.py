import google.generativeai as genai
import PIL.Image
import gradio as gr
import qrcode
import io

genai.configure(api_key="AIzaSyA5EKdYyAENQhuxV9yiVrZDMOtfqK-yLDE")  

model = genai.GenerativeModel('gemini-1.5-flash-latest')

prompt = """
You are an expert Python programmer. Your task is to analyze the provided flowchart image and convert it into clean, functional Python code.

Instructions:
1. Identify the start and end points of the flowchart.
2. Translate decision diamonds (rhombuses) into if/else statements.
3. Translate process boxes (rectangles) into variable assignments or function calls.
4. Translate input/output shapes (parallelograms) into input() and print() functions.
5. Interpret loops and connectors correctly.
6. Generate only the Python code. Do not add any explanations or introductory text.
7. Generate *only one complete Python code block*. Do not repeat any lines. Avoid redundancy.
"""

# 1. Flowchart-to-code function (same as before)
def flowchart_to_code(image):
    if image is None:
        return "Please upload a valid flowchart image."
    
    response = model.generate_content([prompt, image])
    python_code = response.text.replace("```", "").strip()
    return python_code

# 2. Launch interface first (to get the share URL)
interface = gr.Interface(
    fn=flowchart_to_code,
    inputs=gr.Image(type="pil", label="Upload Flowchart Image"),
    outputs=gr.Code(label="Generated Python Code"),
    title="Flowchart to Python Code Generator",
    description="Upload a flowchart image and get the equivalent Python code using AI (Gemini API)."
)

# Launch with prevent_thread_lock=True so code continues
share_url = interface.launch(share=True, prevent_thread_lock=True)[0]

# 3. Generate QR code for the live link
qr = qrcode.make(share_url)
buffer = io.BytesIO()
qr.save(buffer, format="PNG")
buffer.seek(0)

# 4. Show the QR code using a second Gradio interface (optional viewer)
def show_qr():
    return buffer

gr.Interface(
    fn=show_qr,
    inputs=[],
    outputs=gr.Image(type="pil", label="Scan to Open This App"),
    title="Scan QR to Open Flowchart-to-Code Tool"
).launch()