import matplotlib.pyplot as plt
import numpy as np
from typing import Sequence, Optional, Union

def plot_image(image: np.ndarray, title: Optional[str] = None, cmap: Optional[str] = None) -> None:
    """
    Plots a single image with optional custom colormap and title.
    """
    plt.figure(figsize=(8, 6))
    if title:
        plt.title(title, fontsize=14, pad=10)
    
    # Auto-detect grayscale if 2D array
    if cmap is None and len(image.shape) == 2:
        cmap = 'gray'
        
    plt.imshow(image, cmap=cmap)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def plot_result(*args: np.ndarray, titles: Optional[Sequence[str]] = None) -> None:
    """
    Plots multiple images side by side for direct visual comparison.
    """
    number_images = len(args)
    if number_images == 0:
        raise ValueError("At least one image must be passed to plot_result.")

    fig, axes = plt.subplots(nrows=1, ncols=number_images, figsize=(5 * number_images, 5))
    if number_images == 1:
        axes = [axes]

    if titles is None:
        titles = [f"Image {i+1}" for i in range(number_images - 1)] + ["Result"]
    elif len(titles) < number_images:
        titles = list(titles) + [f"Image {i+1}" for i in range(len(titles), number_images)]

    for ax, name, image in zip(axes, titles, args):
        ax.set_title(name, fontsize=12, pad=8)
        cmap = 'gray' if len(image.shape) == 2 else None
        ax.imshow(image, cmap=cmap)
        ax.axis('off')

    fig.tight_layout()
    plt.show()

def plot_histogram(image: np.ndarray) -> None:
    """
    Plots color/intensity distribution histograms for RGB or Grayscale images.
    """
    if len(image.shape) == 2:
        # Grayscale image
        plt.figure(figsize=(8, 4))
        plt.title('Grayscale Histogram', fontsize=12)
        plt.hist(image.ravel(), bins=256, color='black', alpha=0.7, range=(0, 255 if image.max() > 1.0 else 1.0))
        plt.xlabel('Pixel Intensity')
        plt.ylabel('Frequency')
        plt.tight_layout()
        plt.show()
    elif len(image.shape) == 3:
        # RGB Image
        fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(12, 4), sharex=True, sharey=True)
        color_list = ['red', 'green', 'blue']

        for index, (ax, color) in enumerate(zip(axes, color_list)):
            ax.set_title(f'{color.title()} Channel', fontsize=11)
            ax.hist(image[:, :, index].ravel(), bins=256, color=color, alpha=0.7)
            ax.set_xlabel('Pixel Value')
            ax.set_ylabel('Count')

        fig.tight_layout()
        plt.show()
    else:
        raise ValueError("Unsupported image shape for histogram plotting.")