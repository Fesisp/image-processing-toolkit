import pytest
import subprocess
import sys
import os

def test_cli_help():
    result = subprocess.run([sys.executable, "-m", "image_processing.cli", "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "Image Processing Toolkit CLI" in result.stdout

def test_cli_grayscale(tmp_path):
    import numpy as np
    from PIL import Image
    
    img_path = os.path.join(tmp_path, "input.png")
    out_path = os.path.join(tmp_path, "output_gray.png")
    
    img = Image.fromarray(np.ones((50, 50, 3), dtype=np.uint8) * 128)
    img.save(img_path)
    
    result = subprocess.run([
        sys.executable, "-m", "image_processing.cli", "grayscale", img_path, "-o", out_path
    ], capture_output=True, text=True)
    
    assert result.returncode == 0
    assert os.path.exists(out_path)
