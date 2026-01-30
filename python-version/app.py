import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import base64
import io
from enum import Enum
import threading
from services.gemini_service import generate_chibi_pixel_art


class AppState(Enum):
    IDLE = "IDLE"
    LOADING = "LOADING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"


class ChibiPixelizeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chibi Pixelize")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f8fafc")
        
        # State variables
        self.state = AppState.IDLE
        self.source_image = None
        self.source_mime_type = "image/png"
        self.result_image = None
        self.source_image_path = None
        self.source_photo = None
        self.result_photo = None
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#f8fafc")
        header_frame.pack(pady=20)
        
        title_frame = tk.Frame(header_frame, bg="#f8fafc")
        title_frame.pack()
        
        title_label1 = tk.Label(
            title_frame,
            text="Chibi ",
            font=("Arial", 32, "bold"),
            bg="#f8fafc",
            fg="#4f46e5"
        )
        title_label1.pack(side=tk.LEFT)
        
        title_label2 = tk.Label(
            title_frame,
            text="Pixelize",
            font=("Arial", 32, "bold"),
            bg="#f8fafc",
            fg="#ec4899"
        )
        title_label2.pack(side=tk.LEFT)
        
        subtitle = tk.Label(
            header_frame,
            text="Turn your everyday photos into stunning 16-bit chibi masterpieces with the power of AI.",
            font=("Arial", 10),
            bg="#f8fafc",
            fg="#64748b",
            wraplength=500
        )
        subtitle.pack()
        
        # Main content area
        main_frame = tk.Frame(self.root, bg="white", relief=tk.RAISED, borderwidth=2)
        main_frame.pack(padx=40, pady=10, fill=tk.BOTH, expand=True)
        
        # Content grid
        content_frame = tk.Frame(main_frame, bg="white")
        content_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Left side - Source Photo
        left_frame = tk.Frame(content_frame, bg="white")
        left_frame.grid(row=0, column=0, padx=10, sticky="nsew")
        
        left_header = tk.Label(
            left_frame,
            text="📷 Source Photo",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#1e293b"
        )
        left_header.pack(pady=(0, 10))
        
        self.source_canvas = tk.Canvas(
            left_frame,
            width=350,
            height=350,
            bg="#f1f5f9",
            highlightthickness=2,
            highlightbackground="#cbd5e1"
        )
        self.source_canvas.pack()
        
        self.upload_button = tk.Button(
            self.source_canvas,
            text="📤 Click to upload photo",
            font=("Arial", 10),
            bg="white",
            fg="#64748b",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.upload_image
        )
        self.upload_button_window = self.source_canvas.create_window(
            175, 175, window=self.upload_button
        )
        
        # Right side - Pixel Result
        right_frame = tk.Frame(content_frame, bg="white")
        right_frame.grid(row=0, column=1, padx=10, sticky="nsew")
        
        right_header = tk.Label(
            right_frame,
            text="✨ Pixel Result",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#1e293b"
        )
        right_header.pack(pady=(0, 10))
        
        self.result_canvas = tk.Canvas(
            right_frame,
            width=350,
            height=350,
            bg="#f1f5f9",
            highlightthickness=2,
            highlightbackground="#cbd5e1"
        )
        self.result_canvas.pack()
        
        self.result_label = tk.Label(
            self.result_canvas,
            text="🪄 Ready to transform your photo",
            font=("Arial", 10),
            bg="#f1f5f9",
            fg="#94a3b8"
        )
        self.result_label_window = self.result_canvas.create_window(
            175, 175, window=self.result_label
        )
        
        # Configure grid weights
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        content_frame.grid_rowconfigure(0, weight=1)
        
        # Action bar
        action_frame = tk.Frame(main_frame, bg="#f8fafc")
        action_frame.pack(pady=20)
        
        self.generate_button = tk.Button(
            action_frame,
            text="⚡ Generate Pixel Art",
            font=("Arial", 14, "bold"),
            bg="#4f46e5",
            fg="white",
            padx=40,
            pady=15,
            relief=tk.FLAT,
            cursor="hand2",
            state=tk.DISABLED,
            command=self.generate_pixel_art
        )
        self.generate_button.pack()
        
        # Footer
        footer_frame = tk.Frame(self.root, bg="#f8fafc")
        footer_frame.pack(pady=10)
        
        footer_text = tk.Label(
            footer_frame,
            text="© 2026 Chibi Pixelize • Powered by Gemini 2.5",
            font=("Arial", 9),
            bg="#f8fafc",
            fg="#94a3b8"
        )
        footer_text.pack()
        
        footer_prompt = tk.Label(
            footer_frame,
            text='"16-bit pixel art, chibi character, cute, simplified..."',
            font=("Arial", 8, "italic"),
            bg="#f8fafc",
            fg="#94a3b8"
        )
        footer_prompt.pack()
        
    def upload_image(self):
        """Handle image upload"""
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("All files", "*.*")
            ]
        )
        
        if not file_path:
            return
            
        try:
            # Load and display source image
            image = Image.open(file_path)
            self.source_image_path = file_path
            
            # Determine mime type
            if file_path.lower().endswith('.png'):
                self.source_mime_type = 'image/png'
            elif file_path.lower().endswith(('.jpg', '.jpeg')):
                self.source_mime_type = 'image/jpeg'
            elif file_path.lower().endswith('.gif'):
                self.source_mime_type = 'image/gif'
            elif file_path.lower().endswith('.bmp'):
                self.source_mime_type = 'image/bmp'
            else:
                self.source_mime_type = 'image/png'
            
            # Convert to base64
            buffered = io.BytesIO()
            image.save(buffered, format=image.format or "PNG")
            img_bytes = buffered.getvalue()
            self.source_image = base64.b64encode(img_bytes).decode('utf-8')
            
            # Display source image
            self.display_source_image(image)
            
            # Enable generate button
            self.generate_button.config(state=tk.NORMAL)
            
            # Reset result
            self.reset_result()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def display_source_image(self, image):
        """Display the source image on canvas"""
        # Hide upload button
        self.source_canvas.itemconfig(self.upload_button_window, state='hidden')
        
        # Resize image to fit canvas
        image_copy = image.copy()
        image_copy.thumbnail((340, 340), Image.Resampling.LANCZOS)
        
        self.source_photo = ImageTk.PhotoImage(image_copy)
        
        # Clear canvas and display image
        self.source_canvas.delete("all")
        self.source_canvas.create_image(
            175, 175,
            image=self.source_photo,
            anchor=tk.CENTER
        )
        
        # Add reset button
        reset_btn = tk.Button(
            self.source_canvas,
            text="🗑️",
            font=("Arial", 12),
            bg="white",
            fg="#ef4444",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.reset_source
        )
        self.source_canvas.create_window(330, 20, window=reset_btn)
    
    def reset_source(self):
        """Reset source image"""
        self.source_image = None
        self.source_image_path = None
        self.source_photo = None
        
        # Clear canvas and show upload button
        self.source_canvas.delete("all")
        self.upload_button_window = self.source_canvas.create_window(
            175, 175, window=self.upload_button
        )
        self.source_canvas.itemconfig(self.upload_button_window, state='normal')
        
        # Disable generate button
        self.generate_button.config(state=tk.DISABLED)
        
        # Reset result
        self.reset_result()
    
    def reset_result(self):
        """Reset result display"""
        self.result_image = None
        self.result_photo = None
        self.state = AppState.IDLE
        
        # Clear canvas
        self.result_canvas.delete("all")
        
        # Show default message
        self.result_label_window = self.result_canvas.create_window(
            175, 175, window=self.result_label
        )
        self.result_label.config(text="🪄 Ready to transform your photo")
    
    def generate_pixel_art(self):
        """Generate pixel art using Gemini API"""
        if not self.source_image:
            return
        
        # Update UI to loading state
        self.state = AppState.LOADING
        self.generate_button.config(state=tk.DISABLED, text="⏳ Processing...")
        
        # Clear result canvas
        self.result_canvas.delete("all")
        self.result_label.config(text="⏳ Pixelating your soul...")
        self.result_label_window = self.result_canvas.create_window(
            175, 175, window=self.result_label
        )
        
        # Run generation in separate thread
        thread = threading.Thread(target=self._generate_in_thread)
        thread.daemon = True
        thread.start()
    
    def _generate_in_thread(self):
        """Generate pixel art in separate thread"""
        try:
            # Call Gemini API
            result_base64 = generate_chibi_pixel_art(
                self.source_image,
                self.source_mime_type
            )
            
            # Update UI on success (must be done in main thread)
            self.root.after(0, lambda: self._on_generation_success(result_base64))
            
        except Exception as e:
            # Update UI on error (must be done in main thread)
            self.root.after(0, lambda: self._on_generation_error(str(e)))
    
    def _on_generation_success(self, result_base64):
        """Handle successful generation"""
        self.state = AppState.SUCCESS
        self.result_image = result_base64
        
        # Parse base64 data
        if ',' in result_base64:
            base64_data = result_base64.split(',')[1]
        else:
            base64_data = result_base64
        
        # Convert to image
        image_data = base64.b64decode(base64_data)
        image = Image.open(io.BytesIO(image_data))
        
        # Display result
        self.display_result_image(image)
        
        # Re-enable generate button
        self.generate_button.config(state=tk.NORMAL, text="⚡ Generate Pixel Art")
    
    def _on_generation_error(self, error_message):
        """Handle generation error"""
        self.state = AppState.ERROR
        
        # Show error message
        self.result_canvas.delete("all")
        self.result_label.config(text=f"❌ Error: {error_message}", fg="#ef4444")
        self.result_label_window = self.result_canvas.create_window(
            175, 175, window=self.result_label
        )
        
        # Re-enable generate button
        self.generate_button.config(state=tk.NORMAL, text="⚡ Generate Pixel Art")
        
        messagebox.showerror("Generation Error", error_message)
    
    def display_result_image(self, image):
        """Display the result image on canvas"""
        # Resize image to fit canvas
        image_copy = image.copy()
        image_copy.thumbnail((340, 340), Image.Resampling.LANCZOS)
        
        self.result_photo = ImageTk.PhotoImage(image_copy)
        
        # Clear canvas and display image
        self.result_canvas.delete("all")
        self.result_canvas.create_image(
            175, 175,
            image=self.result_photo,
            anchor=tk.CENTER
        )
        
        # Add save button
        save_btn = tk.Button(
            self.result_canvas,
            text="💾 Save",
            font=("Arial", 10, "bold"),
            bg="#4f46e5",
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=8,
            command=self.save_result
        )
        self.result_canvas.create_window(300, 330, window=save_btn)
    
    def save_result(self):
        """Save the result image"""
        if not self.result_image:
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Save pixel art",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        try:
            # Parse base64 data
            if ',' in self.result_image:
                base64_data = self.result_image.split(',')[1]
            else:
                base64_data = self.result_image
            
            # Convert to image and save
            image_data = base64.b64decode(base64_data)
            image = Image.open(io.BytesIO(image_data))
            image.save(file_path)
            
            messagebox.showinfo("Success", "Pixel art saved successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save image: {str(e)}")


def main():
    root = tk.Tk()
    app = ChibiPixelizeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
