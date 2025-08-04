import tkinter as tk
from tkinterdnd2 import TkinterDnD, DND_FILES, DND_TEXT
import pandas as pd
import subprocess
import json
import os
import whisper

class DnDApp:
    def __init__(self, root):
        self.root = root
        self.root.title("speech to text ai")

        # Create a label for dragging and dropping
        label = tk.Label(root, text="Drag and drop something here", width=40, height=10, bg="lightgray")
        label.pack(padx=20, pady=10)

        # Register the label as a drop target
        label.drop_target_register(DND_TEXT, DND_FILES)
        label.dnd_bind('<<Drop>>', self.drop)

        # Create an entry widget
        self.entry = tk.Entry(root, width=50)
        self.entry.pack(padx=20, pady=10)

    def drop(self, event):
        file_path = event.data
        self.entry.delete(0, tk.END)  # Clear the entry
        self.entry.insert(0, file_path)  # Insert dropped data

        # Process the file and capture results
        self.process_file(file_path)
        
    def process_file(self, file_path):
            model = whisper.load_model("turbo", download_root='whisper_model')
            result = model.transcribe(file_path)
            output = tk.Text(self.root)
            output.pack()
            output.insert(tk.END, result['text'])
            return result




# Create the main window
root = TkinterDnD.Tk()
app = DnDApp(root)


# Start the main loop
root.mainloop()