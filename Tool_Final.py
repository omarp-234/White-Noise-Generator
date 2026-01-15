import numpy as np
import tkinter as tk
from tkinter import *
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename
import PIL
from PIL import Image, ImageTk
from functools import partial
import os

### Variables ###

class variables():
    filepath = str(os.getcwd() + "/noise.png")
    cfilepath = str(os.getcwd() + "/c_noise.png")
    width = 512
    height = 512

### Noise Functions ###

def generate_white_noise(width=variables.width, height=variables.height,seed=None):

    rng = np.random.default_rng(seed)
    wnoise = rng.integers(255, size=(height, width), dtype='uint8')


    wimage = Image.fromarray(wnoise)
    #wimage.show()
    print(variables.filepath)
    wimage.save(fp=variables.filepath)

    return wimage


def generate_colour_noise(width=variables.width, height=variables.height,seed=None):

    rng = np.random.default_rng(seed)
    cnoise = rng.integers(255, size=(height, width, 3), dtype='uint8')

    cimage = Image.fromarray(cnoise, 'RGB')
    #cimage.show()
    print(variables.filepath)
    cimage.save(fp=variables.filepath)

    return cimage



## Functions ##

def save_location():
    filename = filedialog.asksaveasfilename(
       defaultextension=".png",
       filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("TIFF files", "*.tiff"), ("All files", "*.*")]
        )
    
    variables.filepath = filename
    if filename:
        save_path_entry.delete(0, END)
        save_path_entry.insert(0, filename)

    return filename

def display_in_canvas(image):
    
    img_copy = image.copy()
    img_copy.thumbnail((512, 512), Image.Resampling.LANCZOS)
    
    photo = ImageTk.PhotoImage(img_copy)
    canvas.image = photo

    canvas.delete("all")
    canvas.create_image(256, 256, image=photo)
    


#def display_image(image):
#    image.show() # Display the generated image
    

##### GUI #####

## Root Window ##

window = Tk()
window.title("White Noise Generator")
window.config(padx=50, pady=50, bg="white")

canvas = tk.Canvas(window, width=512, height=512)
canvas.grid(column=0, row=8, padx=20, rowspan=20, columnspan=20)


## Height & Width Labels & Entries ##

Height_label = Label(text="Height:")
Height_label.grid(column=0, row=1, rowspan=1, pady=5)
Height_label.config(bg="white")

Height_entry = Entry(width=21)
Height_entry.grid(column=1, row=1, pady=5)
Height_entry.insert(0, "512")


Width_label = Label(text="Width:")
Width_label.grid(column=0, row=2, rowspan=1, pady=5)
Width_label.config(bg="white")

Width_entry = Entry(width=21)
Width_entry.grid(column=1, row=2, pady=5)
Width_entry.insert(0, "512")

## Seed ##

seed_label = Label(text="Random Seed:")
seed_label.grid(column=0, row=3, rowspan=1, pady=5)
seed_label.config(bg="white")

seed_entry = Entry(width=21)
seed_entry.grid(column=1, row=3, pady=5)
seed_entry.insert(0, "0")

seed_text = Label(text="(Don't Leave Blank)", font=("Arial", 8), bg="white")
seed_text.grid(column=2, row=3, padx=5)

## Save Path ##

save_path_label = Label(text="Save Path:")
save_path_label.grid(column=0, row=4, rowspan=1, pady=5)
save_path_label.config(bg="white")

save_path_entry = Entry(width=21)
save_path_entry.grid(column=1, row=4, pady=5)

save = Button(text = "Save Location", command=save_location)
save.grid(column=2, row=4,)

# Generate Buttons #

generate_button = Button(text="Generate Noise", command=lambda : display_in_canvas(generate_white_noise(width=int(Width_entry.get()), height=int(Height_entry.get()), seed=int(seed_entry.get()))))
generate_button.grid(column=0, row=5, pady=10)

generate_colour_noise_button = Button(text="Generate Colour Noise", command=lambda: display_in_canvas(generate_colour_noise(width=int(Width_entry.get()), height=int(Height_entry.get()), seed=int(seed_entry.get()))))
generate_colour_noise_button.grid(column=1, row=5, pady=10)

window.mainloop()