from tkinter import*
from tkinter import filedialog
from PIL import ImageGrab
import math
from PIL import Image, ImageTk
from ImageTools import ImageResizer
from tkinter import colorchooser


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
# <--- Highlight system for buttons--->
buttons = [] 

def highlight_button(selected_button):
    for btn in buttons:
        btn.config(bg="SystemButtonFace", relief="raised")  # reset all
    selected_button.config(bg="#cce0ff", relief="sunken")  # highlight selected

# <---fuctions for the Color picker and default colors/buttons as well--->

def pick_color():
    global brush_color, drawing_enabled
    color = colorchooser.askcolor(title="Choose color")
    if color[1]:  # if a color was chosen (not canceled)
        brush_color = color[1]
        drawing_enabled = True
        highlight_button(colorpicker_button)


palette_img = PhotoImage(file="palette.png")
palette_img = palette_img.subsample(30, 30)  # uncomment if it’s too big

colorpicker_button = Button(window, image=palette_img, command=pick_color, borderwidth=3)
colorpicker_button.image = palette_img  # prevent garbage collection
colorpicker_button.place(x=142, y=571)
buttons.append(colorpicker_button)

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
    

purple_image = PhotoImage(file= "Purple.png")
purple_image = purple_image.subsample(3, 3)

red_image = PhotoImage(file="Red.png")
red_image = red_image.subsample(3, 3)

yellow_image = PhotoImage(file="Yellow.png")
yellow_image = yellow_image.subsample(3, 3)

green_image = PhotoImage(file="Green.png")
green_image = green_image.subsample(3, 3)

blue_image = PhotoImage(file="Blue.png")
blue_image = blue_image.subsample(3, 3)

black_image = PhotoImage(file="Black.png")
black_image = black_image.subsample(3, 3)

pink_image = PhotoImage(file="Pink.png")
pink_image = pink_image.subsample(3, 3)

eraser_img = PhotoImage(file="eraser.png")
eraser_img = eraser_img.subsample(50, 50)  

deselect_button = Button(window, text="Deselect", command=deselect, bg="#e0e0e0", activebackground="#d0d0d0")
deselect_button.place(x=142, y=545)
buttons.append(deselect_button)

colbutton = Button(window, image=black_image, command=set_black)
colbutton.place(x=20, y=520)
buttons.append(colbutton)

colbutton1 = Button(window, image=purple_image, command=set_purple)
colbutton1.place(x=20, y=560)
buttons.append(colbutton1)

colbutton2 = Button(window, image=green_image, command=set_green)
colbutton2.place(x=60, y=520)
buttons.append(colbutton2)

colbutton3 = Button(window, image=pink_image, command=set_pink)
colbutton3.place(x=60, y=560)
buttons.append(colbutton3)

colbutton4 = Button(window, image=red_image, command=set_red)
colbutton4.place(x=100, y=520)
buttons.append(colbutton4)

colbutton5 = Button(window, image=yellow_image, command=set_yellow)
colbutton5.place(x=100, y=560)
buttons.append(colbutton5)

eraser_button = Button(window, image=eraser_img, command=set_white, borderwidth=0)
eraser_button.image = eraser_img
eraser_button.place(x=300, y=520)
buttons.append(eraser_button)

add_image_button = Button(window, text='Add Image', command=resizer.add_image, borderwidth=2)
add_image_button.place(x=198, y=545)
buttons.append(add_image_button)

clear_button = Button(window, text="Clear", command=clear_canvas)
clear_button.place(x=142, y=520)






# --- custom oval brush size slider ---
brush_size = 5

brush_slider_canvas = Canvas(window, width=200, height=60, bg="#f0f0f0", highlightthickness=0)
brush_slider_canvas.place(x=370, y=530)

# track and thumb
track = brush_slider_canvas.create_line(15, 30, 185, 30, width=6, fill="#ddd", capstyle=ROUND)
thumb = brush_slider_canvas.create_oval(15 + brush_size * 3, 20, 35 + brush_size * 3, 40,
                                        fill="#f1f8af", outline="#000000")

# labels
brush_slider_canvas.create_text(100, 10, text="Brush Size", font=("Arial", 10))
value_text = brush_slider_canvas.create_text(190, 45, text=str(brush_size),
                                             font=("Arial", 10, "bold"), fill="#333")

def move_thumb(event):
    global brush_size
    x = max(15, min(event.x, 185))  # clamp position
    brush_slider_canvas.coords(thumb, x - 10, 20, x + 10, 40)
    brush_size = int((x - 15) / 3)
    brush_slider_canvas.itemconfig(value_text, text=str(brush_size))  # update number live

brush_slider_canvas.bind("<B1-Motion>", move_thumb)
brush_slider_canvas.bind("<Button-1>", move_thumb)


# --- Saving function ---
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


# --- paint function ---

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
# ---------- proportional resize (paste AFTER creating all widgets, BEFORE mainloop) ----------
# Base window size (should match initial geometry you used)
BASE_W, BASE_H = 920, 620

# list widgets to scale (use the names you already used)
widgets_to_scale = [
    canvas,
    colbutton, colbutton1, colbutton2, colbutton3, colbutton4, colbutton5,
    deselect_button, colorpicker_button, eraser_button,
    add_image_button, clear_button, save_button, brush_slider_canvas
]

# collect baseline geometry (run once)
window.update_idletasks()  # ensure widget sizes & places are ready
base_metrics = {}
for w in widgets_to_scale:
    # some widgets might not exist yet; skip safely if so
    try:
        info = w.place_info()
        bx = int(info.get("x", 0))
        by = int(info.get("y", 0))
        bw = w.winfo_width()
        bh = w.winfo_height()
        base_metrics[w] = {"x": bx, "y": by, "w": bw, "h": bh}
    except Exception:
        # skip if widget not ready or missing
        pass

def resize_proportional(event):
    # only handle main window resize
    if event.widget is not window:
        return

    # compute scale factors relative to base geometry
    sx = max(0.01, event.width / BASE_W)
    sy = max(0.01, event.height / BASE_H)

    # Update each widget's place geometry proportionally
    for w, m in base_metrics.items():
        try:
            new_x = int(m["x"] * sx)
            new_y = int(m["y"] * sy)
            new_w = max(1, int(m["w"] * sx))
            new_h = max(1, int(m["h"] * sy))

            # For canvas we want to keep margins consistent, so update with place_configure
            w.place_configure(x=new_x, y=new_y, width=new_w, height=new_h)
        except Exception:
            # ignore widgets that fail during early startup
            pass

# Bind after metrics collected
window.bind("<Configure>", resize_proportional)
# ---------------------------------------------------------------------------------------------

window.mainloop()