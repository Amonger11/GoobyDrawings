from tkinter import*
from tkinter import filedialog
from PIL import ImageGrab
import math
from PIL import Image, ImageTk
from ImageTools import ImageResizer


window = Tk()
window.geometry("920x620")
brush_color = "black"
brush_size = 5

drawing_enabled = False

canvas = Canvas(window, bg="white", width=900, height=500)
canvas.place(x=10, y=10)

resizer = ImageResizer(canvas) # For adding and resizing Images (See ImageTools)
def clear_canvas():
    canvas.delete("all")  # deletes everything drawn on the canvas

\
# --- Highlight system for buttons---
buttons = [] 

def highlight_button(selected_button):
    for btn in buttons:
        btn.config(bg="SystemButtonFace", relief="raised")  # reset all
    selected_button.config(bg="#cce0ff", relief="sunken")  # highlight selected

def set_black():
    global brush_color, drawing_enabled
    brush_color = "black"
    highlight_button(colbutton)
    drawing_enabled = True

def set_red():
    global brush_color, drawing_enabled
    brush_color = "red"
    highlight_button(colbutton4)
    drawing_enabled = True

def set_green():
    global brush_color, drawing_enabled
    brush_color = "green"
    highlight_button(colbutton2)
    drawing_enabled = True

def set_white():
    global brush_color, drawing_enabled
    brush_color = "white"
    highlight_button(eraser_button)
    drawing_enabled = True

def set_purple():
    global brush_color, drawing_enabled
    brush_color = "purple"
    highlight_button(colbutton1)
    drawing_enabled = True

def set_pink():
    global brush_color, drawing_enabled
    brush_color = "pink"
    highlight_button(colbutton3)
    drawing_enabled = True

def set_yellow():
    global brush_color, drawing_enabled
    brush_color = "yellow"
    highlight_button(colbutton5)
    drawing_enabled = True

def deselect():
    global drawing_enabled
    drawing_enabled = False
    for btn in buttons:
        btn.config(bg="SystemButtonFace", relief="raised")
    highlight_button(deselect_button)

        # Enable resizing again
    if hasattr(resizer, "activate"):
        resizer.activate()


eraser_img = PhotoImage(file="eraser.png")
eraser_img = eraser_img.subsample(50, 50)  

deselect_button = Button(window, text="Deselect", command=deselect, bg="#e0e0e0", activebackground="#d0d0d0")
deselect_button.place(x=140, y=545)
buttons.append(deselect_button)

colbutton = Button(window, text='Black', command=set_black)
colbutton.place(x=20, y=520)
buttons.append(colbutton)

colbutton1 = Button(window, text='purple', command=set_purple)
colbutton1.place(x=20, y=545)
buttons.append(colbutton1)

colbutton2 = Button(window, text='green', command=set_green)
colbutton2.place(x=60, y=520)
buttons.append(colbutton2)

colbutton3 = Button(window, text='pink', command=set_pink)
colbutton3.place(x=60, y=545)
buttons.append(colbutton3)

colbutton4 = Button(window, text='Red', command=set_red)
colbutton4.place(x=100, y=520)
buttons.append(colbutton4)

colbutton5 = Button(window, text='Yellow', command=set_yellow)
colbutton5.place(x=92, y=545)
buttons.append(colbutton5)

eraser_button = Button(window, image=eraser_img, command=set_white, borderwidth=0)
eraser_button.image = eraser_img
eraser_button.place(x=300, y=520)
buttons.append(eraser_button)

add_image_button = Button(window, text='Add Image', command=resizer.add_image)
add_image_button.place(x=200, y=520)
buttons.append(add_image_button)

clear_button = Button(window, text="Clear", command=clear_canvas)
clear_button.place(x=180, y=520)






# --- semi-circular brush size gauge ---
gauge = Canvas(window, width=160, height=100, bg="#f0f0f0", highlightthickness=0)
gauge.place(x=360, y=510)

brush_size = 5
angle = -180 + (brush_size / 50) * 180

def draw_gauge():
    gauge.delete("all")

    # Background shadow / base
    gauge.create_oval(20, 20, 140, 140, outline="#ddd", width=10)

    # Color gradient segments (green → yellow → red)
    for i in range(0, 180, 10):
        color = "#%02x%02x%02x" % (int(min(255, i*1.4)), 255-int(i*1.2), 0)
        gauge.create_arc(20, 20, 140, 140, start=180+i, extent=10, style="arc", outline=color, width=8)

    # Needle
    x = 80 + 45 * math.cos(math.radians(angle))
    y = 80 + 45 * math.sin(math.radians(angle))
    gauge.create_line(80, 80, x, y, fill="blue", width=4)
    gauge.create_oval(75, 75, 85, 85, fill="blue", outline="")

    # Text shadow
    gauge.create_text(81, 59, text=str(brush_size), font=("Arial", 12, "bold"), fill="#aaa")
    # Main text (slightly above)
    gauge.create_text(80, 58, text=str(brush_size), font=("Arial", 12, "bold"), fill="#000")

    # Label
    gauge.create_text(80, 95, text="Brush Size", font=("Arial", 8, "italic"), fill="#555")

def update_gauge(event):
    global brush_size, angle
    ratio = min(max(event.x / 160, 0), 1)  # limit 0–1
    brush_size = int(ratio * 49) + 1
    angle = -180 + (brush_size / 50) * 180
    draw_gauge()

gauge.bind("<B1-Motion>", update_gauge)
gauge.bind("<Button-1>", update_gauge)
draw_gauge()




def save_canvas():
    # Open a save dialog
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
        title="Save your drawing as..."
    )

    # If the user cancels, just exit
    if not file_path:
        return

    # Get the coordinates of the canvas
    x = window.winfo_rootx() + canvas.winfo_x()
    y = window.winfo_rooty() + canvas.winfo_y()
    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()

    # Capture and save the canvas area
    img = ImageGrab.grab().crop((x, y, x1, y1))
    img.save(file_path)
    print(f"✅ Saved as {file_path}")




save_button = Button(window, text="Save", command=save_canvas)
save_button.place(x=240, y=520)
last_x, last_y = None, None  # store last mouse position

def paint(event):
    global last_x, last_y
    if not drawing_enabled:
        return  # stop here if not drawing mode
    if last_x and last_y:
        canvas.create_line(last_x, last_y, event.x, event.y,
                           fill=brush_color, width=brush_size*2,
                           capstyle=ROUND, smooth=True)
    last_x, last_y = event.x, event.y


def reset_last(event):
    global last_x, last_y
    last_x, last_y = None, None

canvas.bind("<B1-Motion>", paint)
canvas.bind("<ButtonRelease-1>", reset_last)
canvas.bind("<Button-1>", reset_last) 

window.title("GoobyDrawings")
window.mainloop()