import os
import cv2
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk
from export_utils import export_csv, export_coco, export_voc
from persistence_utils import save_annotations, load_annotations


class Annotator:
    def __init__(self, master):
        self.master = master
        self.images = []
        self.index = 0
        self.annotations = load_annotations()
        self.current_label = StringVar()
        self.drawing = False
        self.start_x = None
        self.start_y = None

        Label(self.master, text="VisionMark — Smart Image Annotation Tool", font=("Helvetica", 18, "bold")).pack(pady=10)

        self.canvas = Canvas(self.master, width=800, height=500, bg="black")
        self.canvas.pack(pady=10)

        load_btn = Button(self.master, text="📂 Load Images", command=self.select_images, font=("Helvetica", 12))
        load_btn.pack(pady=5)

        
        label_frame = Frame(self.master)
        label_frame.pack(pady=5)
        Label(label_frame, text="Label: ", font=("Helvetica", 12)).pack(side=LEFT)
        Entry(label_frame, textvariable=self.current_label, width=20, font=("Helvetica", 12)).pack(side=LEFT)

      
        export_frame = Frame(self.master)
        export_frame.pack(pady=10)
        Button(export_frame, text="Export CSV", command=lambda: export_csv(self.annotations)).grid(row=0, column=0, padx=5)
        Button(export_frame, text="Export COCO", command=lambda: export_coco(self.annotations)).grid(row=0, column=1, padx=5)
        Button(export_frame, text="Export VOC", command=lambda: export_voc(self.annotations)).grid(row=0, column=2, padx=5)

        self.status = Label(self.master, text="Please load images to begin.", fg="gray")
        self.status.pack()

        self.canvas.bind("<Button-1>", self.on_mouse_down)
        self.canvas.bind("<B1-Motion>", self.on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_mouse_up)

    def select_images(self):
        filetypes = [("Image files", "*.jpg *.jpeg *.png")]
        files = filedialog.askopenfilenames(title="Select Images", filetypes=filetypes)
        if files:
            self.images = list(files)
            self.index = 0
            self.status.config(text=f"{len(self.images)} images loaded.")
            self.load_image()
        else:
            self.status.config(text="No images selected.")

    def load_image(self):
        if not self.images:
            return
        img_path = self.images[self.index]
        img = cv2.imread(img_path)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = cv2.resize(img, (800, 500))
        self.tk_image = ImageTk.PhotoImage(Image.fromarray(img))
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor=NW, image=self.tk_image)
        self.status.config(text=f"Displaying: {os.path.basename(img_path)}")

        if img_path not in self.annotations:
            self.annotations[img_path] = []

      
        for box in self.annotations[img_path]:
            x1, y1, x2, y2, label = box
            self.canvas.create_rectangle(x1, y1, x2, y2, outline="red")
            self.canvas.create_text((x1 + x2)//2, (y1 + y2)//2, text=label, fill="yellow")

    def on_mouse_down(self, event):
        self.drawing = True
        self.start_x = event.x
        self.start_y = event.y

    def on_mouse_drag(self, event):
        if self.drawing:
            self.canvas.delete("preview")
            self.canvas.create_rectangle(self.start_x, self.start_y, event.x, event.y, outline="lime", tag="preview")

    def on_mouse_up(self, event):
        if self.drawing:
            self.drawing = False
            end_x, end_y = event.x, event.y
            label = self.current_label.get()
            if label.strip():
                img_path = self.images[self.index]
                box = (self.start_x, self.start_y, end_x, end_y, label)
                self.annotations[img_path].append(box)
                self.canvas.create_rectangle(self.start_x, self.start_y, end_x, end_y, outline="red")
                self.canvas.create_text((self.start_x + end_x)//2, (self.start_y + end_y)//2, text=label, fill="yellow")
                save_annotations(self.annotations)
            self.canvas.delete("preview")
