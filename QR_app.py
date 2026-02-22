import tkinter as tk
from tkinter import filedialog
import qrcode
from PIL import Image, ImageTk
import datetime
import re
import os
import sys

# 1. Create the main window
window = tk.Tk()

# Get correct base path (works for both .py and .exe)
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

icon_path = os.path.join(base_path, "QRapp_icon.ico")

try:
    # Use iconphoto instead of iconbitmap
    img_icon = ImageTk.PhotoImage(Image.open(icon_path))
    window.iconphoto(False, img_icon)
except Exception as e:
    print(f"Icon not found, using default: {e}")

window.title("QR App")
window.geometry("400x450")

qr_image = None  # Store generated QR image

def gen_qr():
    global qr_image

    url = entry.get().strip()

    # Check if empty
    if not url:
        label.config(text="Please enter a URL!")
        return

    # Validate URL properly
    pattern = re.compile(
        r"^(https?:\/\/)"          # http:// or https://
        r"([\w\-]+\.)+[\w\-]+"     # domain
        r"([\/\w\-.?=&%+]*)?$"     # path/query
    )

    if not pattern.match(url):
        label.config(text="Invalid URL! Must start with http:// or https://")
        return

    try:
        # Generate QR
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )

        qr.add_data(url)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        qr_image = img

        # Resize for display
        img_resized = img.resize((220, 220))
        tk_image = ImageTk.PhotoImage(img_resized)

        qr_label.config(image=tk_image)
        qr_label.image = tk_image

        label.config(text="QR Generated Successfully!")

    except Exception as e:
        label.config(text="Error generating QR.")
        print("Error:", e)

def save_qr():
    if qr_image is None:
        label.config(text="Generate QR first!")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
    )
    
    if file_path:
        qr_image.save(file_path)
        label.config(text="QR Saved Successfully!")

# Entry
entry = tk.Entry(window, width=40)
entry.pack(pady=10)

# Generate Button
generate_button = tk.Button(window, text="Generate QR", command=gen_qr)
generate_button.pack(pady=5)

# QR Display Label
qr_label = tk.Label(window)
qr_label.pack(pady=10)

# Save Button
save_button = tk.Button(window, text="Save QR", command=save_qr)
save_button.pack(pady=5)

#Clear Button
def clear_all():
    entry.delete(0, tk.END)
    qr_label.config(image="")
    label.config(text="")

clear_button = tk.Button(window, text="Clear", command=clear_all)
clear_button.pack(pady=5)

# Status Label
label = tk.Label(window, text="")
label.pack(pady=10)

#footer
year = datetime.datetime.now().year

footer = tk.Label(
    window,
    text=f"© {year} Aayan K Gogoi | QR Generator",
    bg="#2b2b2b",
    fg="white",
    pady=5
)
footer.pack(side="bottom", fill="x")
window.mainloop()


# To convert to Desktop app: pyinstaller --onefile --windowed your_file_name.py