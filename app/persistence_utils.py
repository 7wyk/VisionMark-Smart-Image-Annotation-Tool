import os
import json

ANNOTATION_SAVE_PATH = "saved_annotations.json"

def save_annotations(annotations):
    with open(ANNOTATION_SAVE_PATH, 'w') as f:
        json.dump(annotations, f, indent=2)

def load_annotations():
    if os.path.exists(ANNOTATION_SAVE_PATH):
        with open(ANNOTATION_SAVE_PATH, 'r') as f:
            return json.load(f)
    return {}
