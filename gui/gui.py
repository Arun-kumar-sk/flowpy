import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from PIL import Image
import google.generativeai as genai
import os

# Configure Gemini API
genai.configure(api_key="AIzaSyCcpC4ozY1laqcKPVvZqSmLFe6QjM6KwvM")  # <-- Replace with your actual Gemini API Key

# Function to generate Python code from image
def generate_code():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    if not file_path:
        return

    try:
        img = Image.open(file_path)
    except FileNotFoundError:
        messagebox.showerror("Error", "Image not found.")
        return

    prompt = """
    You are an expert Python programmer. Your task is to analyze the provided flowchart image and convert it into clean, functional Python code.

    Instructions:
    1. Identify the start and end points of the flowchart.
    2. Translate decision diamonds (rhombuses) into `if/else` statements.
    3. Translate process boxes (rectangles) into variable assignments or function calls.
    4. Translate input/output shapes (parallelograms) into `input()` and `print()` functions.
    5. Interpret loops and connectors correctly.
    6. Generate only the Python code. Do not add any explanations or introductory text.
    7. Generate only one complete Python code block. Do not repeat any lines. Avoid redundancy.
    """

    # Call Gemini API
    try:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')
        response = model.generate_content([prompt, img])
        code = response.text.replace("```", "").strip()
    except Exception as e:
        messagebox.showerror("Gemini API Error", str(e))
        return

    # Display the result in the text area
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, code)

# ------------------ GUI Setup ------------------

root = tk.Tk()
root.title("Flowchart to Python Code Converter (Gemini AI)")
root.geometry("800x600")

# Title
tk.Label(root, text="Upload Flowchart Image to Generate Python Code", font=("Helvetica", 16)).pack(pady=10)

# Upload Button
tk.Button(root, text="Upload Image & Generate Code", command=generate_code, font=("Helvetica", 12), bg="#4CAF50", fg="white").pack(pady=10)

# Output Display Box
output_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Courier", 12))
output_box.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()
