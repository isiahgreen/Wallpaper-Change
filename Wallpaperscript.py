import ctypes
import os
import random

# Folder where wallpapers are stored
folder = r"C:\Users\lisiagre\Scripts\Wallpaper_changer"

# Get list of images
images = [img for img in os.listdir(folder) if img.endswith((".jpg", ".png"))]

# Pick a random image
random_image = random.choice(images)

# Full path
image_path = os.path.join(folder, random_image)

# Change wallpaper
ctypes.windll.user32.SystemParametersInfoW(20, 0, image_path, 3)

print(f"Wallpaper changed to: {random_image}")