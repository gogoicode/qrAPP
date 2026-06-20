import tkinter as tk
from tkinter import filedialog
import qrcode
from PIL import Image, ImageTk
import datetime
import re
import os
import sys

# Color Palette (Premium Dark Theme)
BG_COLOR = "#0f172a"          # Slate 900 (Deep Dark blue-gray)
CARD_BG = "#1e293b"           # Slate 800 (Card/surface background)
TEXT_COLOR = "#f8fafc"        # Slate 50 (Very light gray/white)
TEXT_MUTED = "#94a3b8"        # Slate 400 (Muted gray)
ACCENT_COLOR = "#6366f1"      # Indigo 500 (Primary button)
ACCENT_HOVER = "#4f46e5"      # Indigo 600
SAVE_COLOR = "#10b981"        # Emerald 500 (Success/Save button)
SAVE_HOVER = "#059669"        # Emerald 600
CLEAR_COLOR = "#ef4444"       # Red 500 (Danger/Clear button)
CLEAR_HOVER = "#dc2626"       # Red 600
INPUT_BG = "#334155"          # Slate 700 (Input background)
INPUT_BORDER = "#475569"      # Slate 600

# 1. Create the main window
window = tk.Tk()
window.title("QR Generator")
window.geometry("450x580")
window.configure(bg=BG_COLOR)
window.resizable(False, False)

# Get correct base path (works for both .py and .exe)
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

icon_path = os.path.join(base_path, "QRapp_icon.ico")

try:
    img_icon = ImageTk.PhotoImage(Image.open(icon_path))
    window.iconphoto(False, img_icon)
except Exception as e:
    print(f"Icon not found, using default: {e}")

qr_image = None  # Store generated QR image

# Helper function to create interactive buttons with hover animations
def create_button(parent, text, bg, hover_bg, command, fg=TEXT_COLOR):
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=fg,
        activebackground=hover_bg,
        activeforeground=fg,
        font=("Segoe UI", 10, "bold"),
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        relief="flat"
    )
    def on_enter(e):
        btn.config(bg=hover_bg)
    def on_leave(e):
        btn.config(bg=bg)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

def gen_qr():
    global qr_image

    url = entry.get().strip()

    # Check if empty
    if not url:
        status_label.config(text="⚠️ Please enter a URL!", fg="#fbbf24")
        return

    # Validate URL properly
    pattern = re.compile(
        r"^(https?:\/\/)"          # http:// or https://
        r"([\w\-]+\.)+[\w\-]+"     # domain
        r"([\/\w\-.?=&%+]*)?$"     # path/query
    )

    if not pattern.match(url):
        status_label.config(text="❌ Invalid URL! Must start with http:// or https://", fg="#ef4444")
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

        status_label.config(text="✨ QR Generated Successfully!", fg="#34d399")

    except Exception as e:
        status_label.config(text="❌ Error generating QR.", fg="#ef4444")
        print("Error:", e)

def save_qr():
    if qr_image is None:
        status_label.config(text="⚠️ Generate QR first!", fg="#fbbf24")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
    )
    
    if file_path:
        qr_image.save(file_path)
        status_label.config(text="💾 QR Saved Successfully!", fg="#34d399")

def clear_all():
    entry.delete(0, tk.END)
    # Restore placeholder/empty style
    qr_label.config(image="")
    qr_label.image = None
    status_label.config(text="")

# Title / Header Block
header_frame = tk.Frame(window, bg=BG_COLOR)
header_frame.pack(fill="x", pady=(20, 10))

title_label = tk.Label(
    header_frame,
    text="QR Code Generator",
    font=("Segoe UI", 16, "bold"),
    fg=TEXT_COLOR,
    bg=BG_COLOR
)
title_label.pack()

subtitle_label = tk.Label(
    header_frame,
    text="Convert any web link into a high-quality QR code.",
    font=("Segoe UI", 9),
    fg=TEXT_MUTED,
    bg=BG_COLOR
)
subtitle_label.pack(pady=(2, 0))

# Content Card Frame
content_frame = tk.Frame(window, bg=CARD_BG, padx=20, pady=20)
content_frame.pack(fill="both", expand=True, padx=25, pady=(10, 15))

# Input Frame (for clean styling)
input_label = tk.Label(
    content_frame,
    text="Enter URL (must start with http:// or https://):",
    font=("Segoe UI", 9, "bold"),
    fg=TEXT_COLOR,
    bg=CARD_BG
)
input_label.pack(anchor="w", pady=(0, 5))

entry = tk.Entry(
    content_frame,
    font=("Segoe UI", 10),
    bg=INPUT_BG,
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR, # White cursor
    bd=1,
    highlightthickness=1,
    highlightbackground=INPUT_BORDER,
    highlightcolor=ACCENT_COLOR,
    relief="flat"
)
entry.pack(fill="x", ipady=8, pady=(0, 15))

# Generate Button
generate_btn = create_button(
    content_frame,
    text="⚡ Generate QR Code",
    bg=ACCENT_COLOR,
    hover_bg=ACCENT_HOVER,
    command=gen_qr
)
generate_btn.pack(fill="x", pady=(0, 15))

# QR Display Container
qr_container = tk.Frame(content_frame, bg="#ffffff", bd=1, relief="solid")
qr_container.pack(pady=(0, 15))

qr_label = tk.Label(qr_container, bg="#ffffff", width=220, height=220)
qr_label.pack()

# Action Buttons Frame (Save and Clear side by side)
actions_frame = tk.Frame(content_frame, bg=CARD_BG)
actions_frame.pack(fill="x", pady=(0, 10))

save_btn = create_button(
    actions_frame,
    text="💾 Save QR",
    bg=SAVE_COLOR,
    hover_bg=SAVE_HOVER,
    command=save_qr
)
save_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))

clear_btn = create_button(
    actions_frame,
    text="🧹 Clear",
    bg=CLEAR_COLOR,
    hover_bg=CLEAR_HOVER,
    command=clear_all
)
clear_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))

# Status Label
status_label = tk.Label(
    content_frame,
    text="",
    font=("Segoe UI", 9, "bold"),
    bg=CARD_BG,
    fg=TEXT_COLOR
)
status_label.pack(pady=(5, 0))

# Footer
year = datetime.datetime.now().year
footer = tk.Label(
    window,
    text=f"© {year} Aayan K Gogoi | QR Generator",
    font=("Segoe UI", 8),
    bg=BG_COLOR,
    fg=TEXT_MUTED,
    pady=10
)
footer.pack(side="bottom", fill="x")

window.mainloop()


# To convert to Desktop app: pyinstaller --onefile --windowed your_file_name.py