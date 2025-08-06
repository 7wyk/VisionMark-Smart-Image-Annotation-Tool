from tkinter import *
from annotator import Annotator

if __name__ == "__main__":
    root = Tk()
    root.title("AI-Powered Image Annotation Tool")
    root.geometry("1000x700")
    app = Annotator(root)
    root.mainloop()
