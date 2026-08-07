import numpy as np
from skimage.color import rgb2gray
from skimage.exposure import match_histograms
from skimage.metrics import structural_similarity
from typing import Tuple

def find_difference(image1: np.ndarray, image2: np.ndarray) -> Tuple[float, np.ndarray]:
    """
    Calculates structural similarity index (SSIM) and difference matrix between two images.
    
    Returns:
        Tuple[float, np.ndarray]: (SSIM score, normalized difference map [0.0, 1.0])
    """
    if image1.shape != image2.shape:
        raise ValueError(f"Image shapes must match! Got {image1.shape} and {image2.shape}")
        
    gray1 = rgb2gray(image1) if len(image1.shape) == 3 else image1
    gray2 = rgb2gray(image2) if len(image2.shape) == 3 else image2
    
    data_range = float(max(gray1.max() - gray1.min(), gray2.max() - gray2.min()))
    if data_range == 0:
        data_range = 1.0

    score, diff = structural_similarity(gray1, gray2, full=True, data_range=data_range)
    
    min_val, max_val = np.min(diff), np.max(diff)
    if max_val - min_val == 0:
        normalized_diff = np.zeros_like(diff)
    else:
        normalized_diff = (diff - min_val) / (max_val - min_val)
        
    return float(score), normalized_diff

def transfer_histogram(image1: np.ndarray, image2: np.ndarray) -> np.ndarray:
    """
    Matches the color histogram of image1 to match the reference style/color of image2.
    """
    channel_axis = -1 if len(image1.shape) == 3 else None
    matched_image = match_histograms(image1, image2, channel_axis=channel_axis)
    return matched_image
