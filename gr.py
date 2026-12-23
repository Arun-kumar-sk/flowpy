import google.generativeai as genai
import PIL.Image
import gradio as gr


genai.configure(api_key="AIzaSyA5EKdYyAENQhuxV9yiVrZDMOtfqK-yLDE")  

model = genai.GenerativeModel('gemini-1.5-flash-latest')


prompt = """
You are an expert Python programmer. Your task is to analyze the provided flowchart image and convert it into clean, functional Python code.

Instructions:
1. Identify the start and end points of the flowchart.
2. Translate decision diamonds (rhombuses) into `if/else` statements.
3. Translate process boxes (rectangles) into variable assignments or function calls.
4. Translate input/output shapes (parallelograms) into `input()` and `print()` functions.
5. Interpret loops and connectors correctly.
6. Generate only the Python code. Do not add any explanations or introductory text.
7. Generate **only one complete Python code block**. Do not repeat any lines. Avoid redundancy.
8.flowchart begins with a START symbol and contains a specific sequence of decisions and process boxes.
9.If the image does NOT match that exact flowchart, reply with: "This image is not supported. Please upload the correct flowchart."
10.give the explanation for also the output code with the little space
11."Explain the following Python code in a simple and user-understandable way. Start with the heading 'Code Explanation'. Then explain the code line by line using bullet points. Each point should be followed by a line break and a blank line. Do not use asterisks (*); instead, use dashes or spaces. Make sure the explanation is clear and easy to follow." 
"""


def flowchart_to_code(image):
    if image is None:
        return "Please upload a valid flowchart image."
    
    response = model.generate_content([prompt, image])
    python_code = response.text.replace("```", "").strip()
    return python_code

interface = gr.Interface(
    fn=flowchart_to_code,
    inputs=gr.Image(type="pil", label="Upload Flowchart Image"),
    outputs=gr.Code(label="Generated Python Code"),
    title="Flowchart to Python Code Generator",
    description="Upload a flowchart image and get the equivalent Python code using AI (Gemini API)."
)


interface.launch(share=True)
