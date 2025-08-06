🧠 VisionMark — Smart Image Annotation Tool
A sleek image annotation tool built with Python, designed for labeling images using bounding boxes. VisionMark offers a persistent labeling system, intuitive mouse-based drawing, and support for multiple export formats — all in a clean, modern desktop interface.

⚙️ Features
📂 Load multiple images using an elegant file dialog.

🏷️ Manual Label Entry Field – type a label once, reuse it across images until changed.

🎯 Draw bounding boxes interactively with your mouse.

🔁 Persistent Annotations — autosaves as you label.

💾 Export Options (stored in organized folders):

CSV

COCO (JSON)

Pascal VOC (XML)

🧠 Smart UX — displays existing annotations when reloading images.

🖼️ Resizable Canvas with image fit.

🧰 Tech Stack
Python

Tkinter

OpenCV

PIL (Pillow)



📝 How to Use
Click “📂 Load Images” and select the images you want to annotate.

Enter a label in the input box (e.g., cat, car, person). It stays active for future annotations.

Click and drag on the image to draw a bounding box.

Export all annotations using your preferred format:

CSV

COCO

Pascal VOC

📤 Output Example
Each annotation includes:

Image path

Bounding box coordinates

Assigned label

Exported to structured folders under /exports.


