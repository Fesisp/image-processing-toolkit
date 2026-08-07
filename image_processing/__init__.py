from .processing import (
    find_difference,
    transfer_histogram,
    resize_image,
    convert_to_grayscale,
    rotate_image,
    apply_gaussian_blur,
    adjust_brightness_contrast
)
from .utils import (
    read_image,
    save_image,
    plot_image,
    plot_result,
    plot_histogram
)

__version__ = "0.1.0"
__author__ = "Felipe da Silva Spinola"

__all__ = [
    "find_difference",
    "transfer_histogram",
    "resize_image",
    "convert_to_grayscale",
    "rotate_image",
    "apply_gaussian_blur",
    "adjust_brightness_contrast",
    "read_image",
    "save_image",
    "plot_image",
    "plot_result",
    "plot_histogram"
]
