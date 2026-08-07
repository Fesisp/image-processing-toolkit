import numpy as np
from skimage.transform import resize, rotate
from skimage.color import rgb2gray, rgb2hsv, hsv2rgb
from skimage.filters import gaussian
from typing import Tuple, Union

def resize_image(image: np.ndarray, proportion: float) -> np.ndarray:
    """
    Resizes an image maintaining aspect ratio given a proportion scale (0.0 < scale).
    """
    if proportion <= 0:
        raise ValueError("Proportion scale must be greater than 0.")
        
    height = max(1, int(round(image.shape[0] * proportion)))
    width = max(1, int(round(image.shape[1] * proportion)))
    
    return resize(image, (height, width), anti_aliasing=True)

def convert_to_grayscale(image: np.ndarray) -> np.ndarray:
    """
    Converts RGB image to Grayscale format [0.0, 1.0].
    """
    if len(image.shape) == 2:
        return image
    return rgb2gray(image)

def rotate_image(image: np.ndarray, angle: float, resize_canvas: bool = False) -> np.ndarray:
    """
    Rotates an image by specified degrees.
    """
    return rotate(image, angle=angle, resize=resize_canvas)

def apply_gaussian_blur(image: np.ndarray, sigma: float = 1.0) -> np.ndarray:
    """
    Applies Gaussian Blur filtering for noise reduction / smoothing.
    """
    channel_axis = -1 if len(image.shape) == 3 else None
    return gaussian(image, sigma=sigma, channel_axis=channel_axis)

def adjust_brightness_contrast(image: np.ndarray, alpha: float = 1.0, beta: float = 0.0) -> np.ndarray:
    """
    Adjusts brightness and contrast of an image.
    Formula: output = clip(alpha * input + beta)
    - alpha > 1.0 increases contrast, alpha < 1.0 decreases contrast
    - beta > 0 increases brightness, beta < 0 decreases brightness
    """
    img_float = image.astype(np.float64) / 255.0 if image.dtype == np.uint8 else image.copy()
    adjusted = alpha * img_float + beta
    adjusted = np.clip(adjusted, 0.0, 1.0)
    
    if image.dtype == np.uint8:
        return (adjusted * 255).astype(np.uint8)
    return adjusted