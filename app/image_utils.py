import cv2
import os

def augment_image(img_path, save_dir):
    image = cv2.imread(img_path)
    flipped = cv2.flip(image, 1)
    rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

    basename = os.path.splitext(os.path.basename(img_path))[0]
    cv2.imwrite(f"{save_dir}/{basename}_flip.jpg", flipped)
    cv2.imwrite(f"{save_dir}/{basename}_rot90.jpg", rotated)
