import numpy as np
from PIL import Image
from typing import Union, Tuple
import os

def read_image(path: str, is_gray: bool = False) -> np.ndarray:
    """
    Reads an image from a file path using PIL and returns it as a NumPy array.
    Normalizes floating point values or integer arrays consistently.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    
    with Image.open(path) as img:
        if is_gray:
            img = img.convert('L')
        else:
            img = img.convert('RGB')
        return np.array(img)

def save_image(image: np.ndarray, path: str) -> None:
    """
    Saves a NumPy array as an image file. Automatically handles float [0, 1] 
    or uint8 [0, 255] ranges.
    """
    if image.dtype != np.uint8:
        if image.max() <= 1.0:
            image = (image * 255).astype(np.uint8)
        else:
            image = np.clip(image, 0, 255).astype(np.uint8)
            
    img = Image.fromarray(image)
    
    # Create directory structure if it doesn't exist
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    img.save(path)
