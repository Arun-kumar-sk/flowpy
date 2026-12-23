import google.generativeai as genai
import PIL.Image

#i used comments for the understanding of code

# Configuration 
genai.configure(api_key="AIzaSyANnWqq_fo2Xu86s0FfFaKEwHNbPp5eRrM")


# Load the image file
#try:
img = PIL.Image.open("flowchart.png")
#except FileNotFoundError:
    # print("Error: 'image not found' not found. Make sure the image is in the same directory.")
    # exit()

my_model = genai.GenerativeModel('gemini-1.5-flash-latest')

prompt = """
You are an expert Python programmer. Your task is to analyze the provided flowchart image and convert it into clean, functional Python code.

Instructions:
1. Identify the start and end points of the flowchart.
2. Translate decision diamonds (rhombuses) into `if/else` statements.
3. Translate process boxes (rectangles) into variable assignments or function calls.
4. Translate input/output shapes (parallelograms) into `input()` and `print()` functions.
5. Interpret loops and connectors correctly.
6. Generate only the Python code. Do not add any explanations or introductory text.
7."Generate **only one complete Python code block**. Do not repeat any lines. Avoid redundancy."
"""

# Send the image and prompt to the model
print("Generating code from flowchart...")
response = my_model.generate_content([prompt, img])


# Print the Generated Python code
print("\n--- Generated Python Code ---")


python_code = response.text.replace("```", "").strip()
print(python_code)
print("----------------------------------\n")


