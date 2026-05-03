import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk

def open_image():
    file_path = filedialog.askopenfilename(title="Select an Image", filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif")])
    if file_path:
        entry_image_path.delete(0, tk.END)
        entry_image_path.insert(0, file_path)
        load_image_preview(file_path)

def load_image_preview(image_path):
    try:
        original_image = Image.open(image_path)
        original_image.thumbnail((200, 200))
        image_preview = ImageTk.PhotoImage(original_image)
        label_image_preview.config(image=image_preview)
        label_image_preview.image = image_preview  # Keep reference
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load image: {e}")

def save_image(converted_image, format):
    save_path = filedialog.asksaveasfilename(defaultextension=f".{format.lower()}",
        filetypes=[(f"{format.upper()} files", f"*.{format.lower()}")])
    if save_path:
        try:
            converted_image.save(save_path, format=format.upper())
            messagebox.showinfo("Success", f"Image saved as {save_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image: {e}")

def convert_image():
    try:
        file_path = entry_image_path.get()
        format = entry_format.get()
        width = int(entry_width.get()) if entry_width.get() else None
        height = int(entry_height.get()) if entry_height.get() else None

        if not file_path or not format:
            messagebox.showwarning("Warning", "Please select an image and a format.")
            return

        original_image = Image.open(file_path)

        if width and height:
            original_image = original_image.resize((width, height), Image.ANTIALIAS)

        # Convert mode based on transparency need
        if format.upper() == "PNG":
            converted_image = original_image.convert("RGBA")
        else:
            converted_image = original_image.convert("RGB")

        save_image(converted_image, format)
    except ValueError as ve:
        messagebox.showerror("Error", f"Invalid input: {ve}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to convert image: {e}")

# GUI Setup
root = tk.Tk()
root.title("Image Converter")
root.geometry("400x500")
root.resizable(False, False)
root.configure(bg="#f0f0f0")

# Use a valid icon if available
try:
    root.iconbitmap("icon.ico")
except:
    pass

# Image path
label_image_path = tk.Label(root, text="Image Path:", bg="#f0f0f0")
label_image_path.pack(pady=10)
entry_image_path = tk.Entry(root, width=50)
entry_image_path.pack(pady=5)
button_browse = tk.Button(root, text="Browse", command=open_image)
button_browse.pack(pady=5)

# Image preview
label_preview = tk.Label(root, text="Image Preview:", bg="#f0f0f0")
label_preview.pack(pady=10)
label_image_preview = tk.Label(root, bg="#f0f0f0")
label_image_preview.pack(pady=5)

# Resize frame
frame_resize = tk.Frame(root, bg="#f0f0f0")
frame_resize.pack(pady=10)
label_width = tk.Label(frame_resize, text="Width:", bg="#f0f0f0")
label_width.pack(side=tk.LEFT, padx=5)
entry_width = tk.Entry(frame_resize, width=5)
entry_width.pack(side=tk.LEFT, padx=5)
label_height = tk.Label(frame_resize, text="Height:", bg="#f0f0f0")
label_height.pack(side=tk.LEFT, padx=5)
entry_height = tk.Entry(frame_resize, width=5)
entry_height.pack(side=tk.LEFT, padx=5)

# Format dropdown
label_format = tk.Label(root, text="Convert To Format:", bg="#f0f0f0")
label_format.pack(pady=10)
entry_format = ttk.Combobox(root, values=["PNG", "JPEG", "GIF", "BMP"], state="readonly")
entry_format.pack(pady=5)
entry_format.set("PNG")

# Convert button
button_convert = tk.Button(root, text="Convert", command=convert_image)
button_convert.pack(pady=20)

root.mainloop()