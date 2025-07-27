import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
from image_encryptor import ImageEncryptor

class ImageEncryptorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryption Tool")
        self.root.geometry("900x600")
        self.root.minsize(800, 500)
        
        # Set up variables
        self.input_image_path = tk.StringVar()
        self.output_image_path = tk.StringVar()
        self.encryption_method = tk.StringVar(value="swap")
        self.swap_pattern = tk.StringVar(value="BGR")
        self.math_operation = tk.StringVar(value="xor")
        self.math_value = tk.IntVar(value=50)
        self.shuffle_seed = tk.IntVar(value=42)
        
        # Image holders
        self.original_image = None
        self.encrypted_image = None
        self.original_photo = None
        self.encrypted_photo = None
        self.encryptor = None
        
        # Create UI
        self.create_ui()
    
    def create_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel (controls)
        left_panel = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Right panel (image preview)
        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Image selection
        ttk.Label(left_panel, text="Input Image:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(left_panel, textvariable=self.input_image_path, width=30).grid(row=0, column=1, pady=5)
        ttk.Button(left_panel, text="Browse...", command=self.browse_input).grid(row=0, column=2, padx=5, pady=5)
        
        ttk.Label(left_panel, text="Output Image:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(left_panel, textvariable=self.output_image_path, width=30).grid(row=1, column=1, pady=5)
        ttk.Button(left_panel, text="Browse...", command=self.browse_output).grid(row=1, column=2, padx=5, pady=5)
        
        # Encryption method selection
        ttk.Label(left_panel, text="Encryption Method:").grid(row=2, column=0, sticky=tk.W, pady=5)
        method_frame = ttk.Frame(left_panel)
        method_frame.grid(row=2, column=1, columnspan=2, sticky=tk.W, pady=5)
        
        methods = [("RGB Swap", "swap"), ("Math Operation", "math"), 
                  ("Pixel Shuffle", "shuffle"), ("Pixel Unshuffle", "unshuffle")]
        
        for i, (text, value) in enumerate(methods):
            ttk.Radiobutton(method_frame, text=text, value=value, 
                           variable=self.encryption_method, 
                           command=self.update_method_options).grid(row=0, column=i, padx=5)
        
        # Method-specific options frame
        self.method_options_frame = ttk.LabelFrame(left_panel, text="Method Options", padding="10")
        self.method_options_frame.grid(row=3, column=0, columnspan=3, sticky=tk.EW, pady=10)
        
        # Create all method option widgets (we'll show/hide as needed)
        # 1. Swap options
        self.swap_frame = ttk.Frame(self.method_options_frame)
        ttk.Label(self.swap_frame, text="Channel Pattern:").grid(row=0, column=0, sticky=tk.W, pady=5)
        patterns = ["RGB", "RBG", "GRB", "GBR", "BRG", "BGR"]
        ttk.Combobox(self.swap_frame, textvariable=self.swap_pattern, 
                    values=patterns, width=10).grid(row=0, column=1, sticky=tk.W, pady=5)
        
        # 2. Math options
        self.math_frame = ttk.Frame(self.method_options_frame)
        ttk.Label(self.math_frame, text="Operation:").grid(row=0, column=0, sticky=tk.W, pady=5)
        operations = ["add", "subtract", "xor", "multiply"]
        ttk.Combobox(self.math_frame, textvariable=self.math_operation, 
                    values=operations, width=10).grid(row=0, column=1, sticky=tk.W, pady=5)
        
        ttk.Label(self.math_frame, text="Value:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Spinbox(self.math_frame, from_=0, to=255, textvariable=self.math_value, 
                   width=10).grid(row=1, column=1, sticky=tk.W, pady=5)
        
        # 3. Shuffle/Unshuffle options
        self.shuffle_frame = ttk.Frame(self.method_options_frame)
        ttk.Label(self.shuffle_frame, text="Random Seed:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Spinbox(self.shuffle_frame, from_=0, to=9999, textvariable=self.shuffle_seed, 
                   width=10).grid(row=0, column=1, sticky=tk.W, pady=5)
        
        # Action buttons
        button_frame = ttk.Frame(left_panel)
        button_frame.grid(row=4, column=0, columnspan=3, pady=10)
        
        ttk.Button(button_frame, text="Process Image", command=self.process_image).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Save Result", command=self.save_result).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Exit", command=self.root.quit).grid(row=0, column=2, padx=5)
        
        # Image preview area
        preview_frame = ttk.LabelFrame(right_panel, text="Image Preview", padding="10")
        preview_frame.pack(fill=tk.BOTH, expand=True)
        
        # Original image preview
        original_frame = ttk.LabelFrame(preview_frame, text="Original Image")
        original_frame.grid(row=0, column=0, padx=5, pady=5, sticky=tk.NSEW)
        self.original_canvas = tk.Canvas(original_frame, bg="white")
        self.original_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Encrypted image preview
        encrypted_frame = ttk.LabelFrame(preview_frame, text="Processed Image")
        encrypted_frame.grid(row=0, column=1, padx=5, pady=5, sticky=tk.NSEW)
        self.encrypted_canvas = tk.Canvas(encrypted_frame, bg="white")
        self.encrypted_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Configure grid weights
        preview_frame.grid_columnconfigure(0, weight=1)
        preview_frame.grid_columnconfigure(1, weight=1)
        preview_frame.grid_rowconfigure(0, weight=1)
        
        # Show initial method options
        self.update_method_options()
    
    def update_method_options(self):
        # Hide all frames first
        for frame in [self.swap_frame, self.math_frame, self.shuffle_frame]:
            for widget in frame.winfo_children():
                widget.grid_remove()
            frame.grid_remove()
        
        # Show the appropriate frame based on selected method
        method = self.encryption_method.get()
        if method == "swap":
            self.swap_frame.grid(row=0, column=0, sticky=tk.W)
            for widget in self.swap_frame.winfo_children():
                widget.grid()
        elif method == "math":
            self.math_frame.grid(row=0, column=0, sticky=tk.W)
            for widget in self.math_frame.winfo_children():
                widget.grid()
        elif method in ["shuffle", "unshuffle"]:
            self.shuffle_frame.grid(row=0, column=0, sticky=tk.W)
            for widget in self.shuffle_frame.winfo_children():
                widget.grid()
    
    def browse_input(self):
        filetypes = [("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif"), ("All files", "*.*")]
        filename = filedialog.askopenfilename(title="Select Input Image", filetypes=filetypes)
        if filename:
            self.input_image_path.set(filename)
            # Auto-generate output filename
            base_dir = os.path.dirname(filename)
            base_name = os.path.splitext(os.path.basename(filename))[0]
            output_filename = os.path.join(base_dir, f"{base_name}_encrypted.png")
            self.output_image_path.set(output_filename)
            # Load and display the image
            self.load_input_image()
    
    def browse_output(self):
        filetypes = [("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
        filename = filedialog.asksaveasfilename(title="Save Output Image", filetypes=filetypes, 
                                              defaultextension=".png")
        if filename:
            self.output_image_path.set(filename)
    
    def load_input_image(self):
        try:
            # Load the image
            self.original_image = Image.open(self.input_image_path.get())
            
            # Resize for display if needed
            self.display_image(self.original_image, self.original_canvas, "original")
            
            # Clear the encrypted image display
            self.encrypted_canvas.delete("all")
            self.encrypted_photo = None
            self.encrypted_image = None
            
            # Create encryptor
            self.encryptor = ImageEncryptor(self.input_image_path.get())
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {e}")
    
    def display_image(self, image, canvas, image_type):
        # Get canvas dimensions
        canvas_width = canvas.winfo_width() or 300
        canvas_height = canvas.winfo_height() or 300
        
        # Resize image to fit canvas while maintaining aspect ratio
        img_width, img_height = image.size
        ratio = min(canvas_width/img_width, canvas_height/img_height)
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)
        
        # Resize the image for display
        resized_img = image.resize((new_width, new_height), Image.LANCZOS)
        
        # Convert to PhotoImage and keep a reference
        photo = ImageTk.PhotoImage(resized_img)
        if image_type == "original":
            self.original_photo = photo
        else:
            self.encrypted_photo = photo
        
        # Clear canvas and display image
        canvas.delete("all")
        canvas.create_image(canvas_width//2, canvas_height//2, image=photo, anchor=tk.CENTER)
    
    def process_image(self):
        if not self.encryptor:
            messagebox.showwarning("Warning", "Please load an input image first.")
            return
        
        try:
            # Apply the selected encryption method
            method = self.encryption_method.get()
            
            if method == "swap":
                pattern = self.swap_pattern.get()
                self.encrypted_image = self.encryptor.swap_rgb_channels(pattern)
            
            elif method == "math":
                operation = self.math_operation.get()
                value = self.math_value.get()
                self.encrypted_image = self.encryptor.apply_math_operation(operation, value)
            
            elif method == "shuffle":
                seed = self.shuffle_seed.get()
                self.encrypted_image = self.encryptor.pixel_shuffle(seed)
            
            elif method == "unshuffle":
                seed = self.shuffle_seed.get()
                self.encrypted_image = self.encryptor.pixel_unshuffle(seed)
            
            # Display the encrypted image
            if self.encrypted_image:
                self.display_image(self.encrypted_image, self.encrypted_canvas, "encrypted")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process image: {e}")
    
    def save_result(self):
        if not self.encrypted_image:
            messagebox.showwarning("Warning", "No processed image to save. Please process an image first.")
            return
        
        output_path = self.output_image_path.get()
        if not output_path:
            self.browse_output()
            output_path = self.output_image_path.get()
            if not output_path:
                return
        
        try:
            self.encrypted_image.save(output_path)
            messagebox.showinfo("Success", f"Image saved to {output_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image: {e}")


def main():
    root = tk.Tk()
    app = ImageEncryptorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()