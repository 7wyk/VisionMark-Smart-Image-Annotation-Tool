import os
import csv
import json
import xml.etree.ElementTree as ET

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def export_csv(annotations):
    ensure_dir("exports/csv")
    for img_path, boxes in annotations.items():
        name = os.path.splitext(os.path.basename(img_path))[0]
        with open(f"exports/csv/{name}.csv", "w", newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["x1", "y1", "x2", "y2", "label"])
            for box in boxes:
                writer.writerow(box)

def export_coco(annotations):
    ensure_dir("exports/coco")
    coco = {"annotations": []}
    for img_path, boxes in annotations.items():
        name = os.path.splitext(os.path.basename(img_path))[0]
        for i, (x1, y1, x2, y2, label) in enumerate(boxes):
            coco["annotations"].append({
                "image": name,
                "bbox": [x1, y1, x2 - x1, y2 - y1],
                "label": label
            })
    with open("exports/coco/annotations.json", "w") as f:
        json.dump(coco, f, indent=2)

def export_voc(annotations):
    ensure_dir("exports/voc")
    for img_path, boxes in annotations.items():
        name = os.path.splitext(os.path.basename(img_path))[0]
        annotation = ET.Element("annotation")
        for (x1, y1, x2, y2, label) in boxes:
            obj = ET.SubElement(annotation, "object")
            ET.SubElement(obj, "name").text = label
            bndbox = ET.SubElement(obj, "bndbox")
            for tag, val in zip(["xmin", "ymin", "xmax", "ymax"], [x1, y1, x2, y2]):
                ET.SubElement(bndbox, tag).text = str(val)

        tree = ET.ElementTree(annotation)
        tree.write(f"exports/voc/{name}.xml")
