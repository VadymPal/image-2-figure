import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText
from pathlib import Path

# Local modules
from generate_image import generate_image
from veo_generator import create_video


class MakeMe3DApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Make Me 3D - Image to Video")
        self.geometry("640x420")

        # State
        self.input_image_path: str | None = None

        # Widgets
        self._build_widgets()

        # Check API key
        self.api_key = os.environ.get("GOOGLE_API_KEY")
        if not self.api_key:
            self.log("WARNING: GOOGLE_API_KEY is not set. Set it in your environment or .env file.")

    def _build_widgets(self):
        # Project name
        frm_top = tk.Frame(self)
        frm_top.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(frm_top, text="Project name (folder):").pack(side=tk.LEFT)
        self.project_name_var = tk.StringVar()
        self.project_entry = tk.Entry(frm_top, textvariable=self.project_name_var, width=30)
        self.project_entry.pack(side=tk.LEFT, padx=8)

        # Input image chooser
        frm_file = tk.Frame(self)
        frm_file.pack(fill=tk.X, padx=10)

        self.input_label_var = tk.StringVar(value="No image selected")
        tk.Button(frm_file, text="Choose Input Image", command=self.choose_input).pack(side=tk.LEFT)
        tk.Label(frm_file, textvariable=self.input_label_var, anchor="w").pack(side=tk.LEFT, padx=8)

        # Run button
        frm_run = tk.Frame(self)
        frm_run.pack(fill=tk.X, padx=10, pady=10)

        self.run_btn = tk.Button(frm_run, text="Generate Image and Video", command=self.on_run)
        self.run_btn.pack(side=tk.LEFT)

        # Log area
        tk.Label(self, text="Log:").pack(anchor="w", padx=10)
        self.log_area = ScrolledText(self, height=14, state=tk.DISABLED)
        self.log_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

    def log(self, msg: str):
        self.log_area.configure(state=tk.NORMAL)
        self.log_area.insert(tk.END, msg + "\n")
        self.log_area.see(tk.END)
        self.log_area.configure(state=tk.DISABLED)
        self.update_idletasks()

    def choose_input(self):
        filetypes = (
            ("Image files", "*.jpg *.jpeg *.png *.webp *.bmp"),
            ("All files", "*.*"),
        )
        path = filedialog.askopenfilename(title="Select input image", filetypes=filetypes)
        if path:
            self.input_image_path = path
            self.input_label_var.set(Path(path).name)
            self.log(f"Selected input image: {path}")

    def on_run(self):
        project = self.project_name_var.get().strip()
        if not project:
            messagebox.showerror("Validation", "Please enter a project name (folder).")
            return
        if not self.input_image_path:
            messagebox.showerror("Validation", "Please choose an input image file.")
            return
        # Disable button while running
        self.run_btn.configure(state=tk.DISABLED)
        threading.Thread(target=self._run_pipeline, args=(project, self.input_image_path), daemon=True).start()

    def _run_pipeline(self, project: str, input_image: str):
        try:
            # Create project folder (relative to script directory)
            base_dir = Path(__file__).resolve().parent
            project_dir = base_dir / project
            project_dir.mkdir(parents=True, exist_ok=True)
            self.log(f"Output directory: {project_dir}")

            # Generate image
            self.log("Generating image with generate_image.py ...")
            gen_img_prefix = str(project_dir / "generated_image")
            generated_image_path = generate_image([input_image], file_name=gen_img_prefix)
            if not generated_image_path:
                raise RuntimeError("Image generation returned no file path.")
            self.log(f"Generated image: {generated_image_path}")

            # Generate video
            self.log("Generating video with veo_generator.py ... This may take several minutes...")
            gen_vid_prefix = str(project_dir / "generated_video")
            generated_video_path = create_video(video_name=gen_vid_prefix, input_image=generated_image_path)
            self.log(f"Generated video: {generated_video_path}")

            messagebox.showinfo("Success", f"Finished!\nImage: {generated_image_path}\nVideo: {generated_video_path}")
        except Exception as e:
            self.log(f"ERROR: {e}")
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            self.run_btn.configure(state=tk.NORMAL)


def main():
    app = MakeMe3DApp()
    app.mainloop()


if __name__ == "__main__":
    main()
