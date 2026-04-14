import tkinter as tk
import turtle as trtl
from PIL import ImageGrab, Image


BLOCK_SIZE = 21
TRTL_START_LOC = 220


message = "To be or not to be that is the question" # Your secret message here


# Convert message directly to ASCII values (0-255)
# We no longer need to convert to bits!
characters_as_ints = [ord(cha) for cha in message]


screen = trtl.getscreen()
screen.colormode(255) # IMPORTANT: Allows us to use RGB values 0-255
screen.setup(1.0, 1.0, startx=0, starty=0)


painter = trtl.Turtle()
painter.penup()
painter.speed(0)
painter.shape("square")


# 1. START MARKER (Red)
painter.goto(-TRTL_START_LOC, TRTL_START_LOC)
painter.color(255, 0, 0)
painter.stamp()


# 2. ENCODE MESSAGE
# We move the turtle and change the BLUE channel to the character's value
chars_per_row = 8
index = 0


for val in characters_as_ints:
    # Calculate grid position
    col = index % chars_per_row
    row = index // chars_per_row
   
    x = -TRTL_START_LOC + (col * BLOCK_SIZE)
    y = (TRTL_START_LOC - BLOCK_SIZE) - (row * BLOCK_SIZE)
   
    painter.goto(x, y)
   
    # Use the ASCII value for the Blue channel.
    # Red and Green are set to 0 to keep it looking 'blueish'
    painter.color(0, 0, val)
    painter.stamp()
    index += 1


# --- Screen Capture Logic (Same as original) ---
def create_image():
    root = trtl.getcanvas().winfo_toplevel()
    x0 = root.winfo_rootx()
    y0 = root.winfo_rooty()
    x1 = x0 + root.winfo_width()
    y1 = y0 + root.winfo_height()
    painter.hideturtle()
    ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")
   
try:
  create_image()
  tk.messagebox.showinfo(message="Your screenshot was captured in the output.png file.")
except:
  tk.messagebox.showinfo(message="Take a manual sreenshot of the encoding.\nSave/rename the file to \"output\".\nClose the window when done.")
  trtl.mainloop()


answer = tk.messagebox.askyesno(message="Is your output file correct?")
if not answer:
  tk.messagebox.showinfo(message="Take a manual sreenshot of the encoding.\nSave/rename the file to \"output.png\".\nClose the window when done.")
  trtl.mainloop()

