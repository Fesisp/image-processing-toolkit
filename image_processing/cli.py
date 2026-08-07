import os
import argparse
import sys
import numpy as np

def main():
    # Force UTF-8 stdout encoding for Windows console compatibility
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')

    parser = argparse.ArgumentParser(description="Image Processing Toolkit CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available subcommands")

    # Command: diff
    diff_parser = subparsers.add_parser("diff", help="Calculate difference map and SSIM score")
    diff_parser.add_argument("img1", help="Path to first image")
    diff_parser.add_argument("img2", help="Path to second image")
    diff_parser.add_argument("-o", "--output", help="Path to save output difference map")

    # Command: resize
    resize_parser = subparsers.add_parser("resize", help="Resize image by proportion")
    resize_parser.add_argument("input", help="Path to input image")
    resize_parser.add_argument("scale", type=float, help="Scale proportion")
    resize_parser.add_argument("-o", "--output", required=True, help="Path to save resized image")

    # Command: grayscale
    gray_parser = subparsers.add_parser("grayscale", help="Convert image to grayscale")
    gray_parser.add_argument("input", help="Path to input image")
    gray_parser.add_argument("-o", "--output", required=True, help="Path to save grayscale image")

    # Command: blur
    blur_parser = subparsers.add_parser("blur", help="Apply Gaussian blur to image")
    blur_parser.add_argument("input", help="Path to input image")
    blur_parser.add_argument("--sigma", type=float, default=1.0, help="Blur radius")
    blur_parser.add_argument("-o", "--output", required=True, help="Path to save blurred image")

    # Command: rotate
    rotate_parser = subparsers.add_parser("rotate", help="Rotate image by specified angle")
    rotate_parser.add_argument("input", help="Path to input image")
    rotate_parser.add_argument("angle", type=float, help="Angle in degrees")
    rotate_parser.add_argument("-o", "--output", required=True, help="Path to save rotated image")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    from image_processing import (
        read_image,
        save_image,
        find_difference,
        resize_image,
        convert_to_grayscale,
        rotate_image,
        apply_gaussian_blur,
        adjust_brightness_contrast
    )

    if args.command == "diff":
        img1 = read_image(args.img1)
        img2 = read_image(args.img2)
        score, diff_map = find_difference(img1, img2)
        print(f"[+] SSIM Similarity Score: {score:.4f}")
        if args.output:
            save_image(diff_map, args.output)
            print(f"[+] Difference map saved to: {args.output}")

    elif args.command == "resize":
        img = read_image(args.input)
        resized = resize_image(img, args.scale)
        save_image(resized, args.output)
        print(f"[+] Image resized to shape {resized.shape} and saved to: {args.output}")

    elif args.command == "grayscale":
        img = read_image(args.input)
        gray = convert_to_grayscale(img)
        save_image(gray, args.output)
        print(f"[+] Image converted to grayscale and saved to: {args.output}")

    elif args.command == "blur":
        img = read_image(args.input)
        blurred = apply_gaussian_blur(img, sigma=args.sigma)
        save_image(blurred, args.output)
        print(f"[+] Gaussian blur (sigma={args.sigma}) applied and saved to: {args.output}")

    elif args.command == "rotate":
        img = read_image(args.input)
        rotated = rotate_image(img, args.angle)
        save_image(rotated, args.output)
        print(f"[+] Image rotated by {args.angle} degrees and saved to: {args.output}")

if __name__ == "__main__":
    main()
