import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

# Define a class or functions to reuse in your main file
class ImageResizer:
    def __init__(self, canvas):
        self.canvas = canvas
        self.img = None
        self.img_tk = None
        self.img_id = None
        self.handle_id = None
        self.resizing = False

    def add_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        if not file_path:
            return

        self.img = Image.open(file_path)
        self.img_tk = ImageTk.PhotoImage(self.img)
        x, y = 100, 100
        self.img_id = self.canvas.create_image(x, y, anchor="nw", image=self.img_tk)

        # Create the blue resize handle
        self.handle_id = self.canvas.create_rectangle(
            x + self.img.width - 10,
            y + self.img.height - 10,
            x + self.img.width,
            y + self.img.height,
            fill="blue"
        )

        # Bind only the handle to resize events
        self.canvas.tag_bind(self.handle_id, "<Button-1>", self.start_resize)
        self.canvas.tag_bind(self.handle_id, "<B1-Motion>", self.do_resize)
        self.canvas.tag_bind(self.handle_id, "<ButtonRelease-1>", self.stop_resize)

    def start_resize(self, event):
        self.resizing = True

    def do_resize(self, event):
        if not self.resizing or not self.img_id:
            return

        x0, y0 = self.canvas.coords(self.img_id)
        new_w = max(20, event.x - x0)
        new_h = max(20, event.y - y0)

        resized_img = self.img.resize((int(new_w), int(new_h)), Image.LANCZOS)
        self.img_tk = ImageTk.PhotoImage(resized_img)
        self.canvas.itemconfig(self.img_id, image=self.img_tk)

        self.canvas.coords(self.handle_id, event.x - 10, event.y - 10, event.x, event.y)

    def stop_resize(self, event):
        self.resizing = False