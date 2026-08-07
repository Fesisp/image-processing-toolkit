import pytest
import numpy as np
import os
from image_processing import (
    find_difference,
    transfer_histogram,
    resize_image,
    convert_to_grayscale,
    rotate_image,
    apply_gaussian_blur,
    adjust_brightness_contrast,
    save_image,
    read_image
)

@pytest.fixture
def sample_images():
    img1 = np.zeros((100, 100, 3), dtype=np.uint8)
    img1[25:75, 25:75] = [255, 0, 0] # Red square
    
    img2 = np.zeros((100, 100, 3), dtype=np.uint8)
    img2[30:70, 30:70] = [255, 0, 0] # Slightly smaller red square
    return img1, img2

def test_find_difference(sample_images):
    img1, img2 = sample_images
    score, diff = find_difference(img1, img2)
    assert 0.0 <= score <= 1.0
    assert diff.shape == (100, 100)
    assert diff.min() >= 0.0 and diff.max() <= 1.0

def test_find_difference_shape_mismatch():
    img1 = np.zeros((100, 100, 3), dtype=np.uint8)
    img2 = np.zeros((50, 50, 3), dtype=np.uint8)
    with pytest.raises(ValueError):
        find_difference(img1, img2)

def test_resize_image(sample_images):
    img1, _ = sample_images
    resized = resize_image(img1, 0.5)
    assert resized.shape == (50, 50, 3)

def test_convert_to_grayscale(sample_images):
    img1, _ = sample_images
    gray = convert_to_grayscale(img1)
    assert len(gray.shape) == 2
    assert gray.shape == (100, 100)

def test_rotate_image(sample_images):
    img1, _ = sample_images
    rotated = rotate_image(img1, 90)
    assert rotated.shape == img1.shape

def test_apply_gaussian_blur(sample_images):
    img1, _ = sample_images
    blurred = apply_gaussian_blur(img1, sigma=2.0)
    assert blurred.shape == img1.shape

def test_adjust_brightness_contrast(sample_images):
    img1, _ = sample_images
    adjusted = adjust_brightness_contrast(img1, alpha=1.2, beta=0.1)
    assert adjusted.shape == img1.shape

def test_io_save_and_read(tmp_path, sample_images):
    img1, _ = sample_images
    file_path = os.path.join(tmp_path, "test_output.png")
    
    save_image(img1, file_path)
    assert os.path.exists(file_path)
    
    loaded_img = read_image(file_path)
    assert loaded_img.shape == img1.shape
