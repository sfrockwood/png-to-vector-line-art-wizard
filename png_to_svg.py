#!/usr/bin/env python3
"""
PNG to SVG Converter
Converts PNG images to vector SVG format suitable for Figma
Uses potrace command-line tool directly
"""

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image


def preprocess_image(image_path, threshold=128, invert=False):
    """
    Load and preprocess PNG image for vectorization
    Saves as temporary BMP file for potrace

    Args:
        image_path: Path to PNG file
        threshold: Brightness threshold for binary conversion (0-255)
        invert: If True, invert the image (light becomes dark, dark becomes light)

    Returns:
        Path to temporary BMP file
    """
    # Open image
    img = Image.open(image_path)

    # Convert to grayscale if needed
    if img.mode == 'RGBA':
        # Handle transparency by creating white background
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])  # Use alpha channel as mask
        img = background
    elif img.mode != 'L':
        img = img.convert('L')
    else:
        img = img.convert('L')

    # Invert if requested (for light images on white backgrounds)
    if invert:
        img = img.point(lambda p: 255 - p)

    # Convert to binary bitmap
    img = img.point(lambda p: p > threshold and 255)

    # Save as temporary BMP for potrace
    temp_bmp = tempfile.NamedTemporaryFile(suffix='.bmp', delete=False)
    img.save(temp_bmp.name, 'BMP')
    temp_bmp.close()

    return temp_bmp.name


def trace_to_svg(bmp_path, output_path, smoothing=1.0, white_fill=False):
    """
    Trace bitmap to vector paths using potrace CLI

    Args:
        bmp_path: Path to BMP file
        output_path: Output SVG file path
        smoothing: Corner smoothing parameter (0.0-1.3, default 1.0)
        white_fill: If True, use white fill instead of black
    """
    # Build potrace command
    cmd = [
        'potrace',
        '-s',  # SVG output
        '-o', str(output_path),
        '-a', str(smoothing),  # Corner threshold (alphamax)
        '-t', '2',  # Suppress speckles of up to 2 pixels
        '-O', '0.2',  # Curve optimization tolerance
        str(bmp_path)
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True
        )

        # Post-process to change fill color if requested
        if white_fill:
            with open(output_path, 'r') as f:
                svg_content = f.read()

            # Replace black fill with white
            svg_content = svg_content.replace('fill="#000000"', 'fill="#ffffff"')

            with open(output_path, 'w') as f:
                f.write(svg_content)

    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Potrace failed: {e.stderr}")
    except FileNotFoundError:
        raise RuntimeError(
            "Potrace not found. Please install it:\n"
            "  macOS: brew install potrace\n"
            "  Ubuntu: sudo apt-get install potrace\n"
            "  Fedora: sudo dnf install potrace"
        )


def convert_png_to_svg(input_path, output_path=None, threshold=128, smoothing=1.0, invert=False, white_fill=False):
    """
    Main conversion function

    Args:
        input_path: Input PNG file path
        output_path: Output SVG file path (optional, auto-generated if not provided)
        threshold: Brightness threshold for binary conversion (0-255)
        smoothing: Corner smoothing parameter (0.0-1.3)
        invert: If True, invert the image before tracing
        white_fill: If True, use white fill for paths instead of black
    """
    input_path = Path(input_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if not input_path.suffix.lower() in ['.png', '.jpg', '.jpeg', '.bmp', '.gif']:
        raise ValueError(f"Unsupported file format: {input_path.suffix}")

    # Generate output path if not provided
    if output_path is None:
        output_path = input_path.with_suffix('.svg')
    else:
        output_path = Path(output_path)

    # Ensure output directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Converting {input_path.name}...", end=' ')

    try:
        # Process image
        temp_bmp = preprocess_image(input_path, threshold, invert)

        # Trace and save
        trace_to_svg(temp_bmp, output_path, smoothing, white_fill)

        # Clean up temp file
        Path(temp_bmp).unlink()

        # Get output size
        with Image.open(input_path) as img:
            width, height = img.size

        print(f"✓")
        print(f"  Output: {output_path}")
        print(f"  Size: {width}x{height}px")

    except Exception as e:
        print(f"✗")
        raise


def main():
    parser = argparse.ArgumentParser(
        description='Convert PNG images to SVG vector format for Figma',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # White line art (default)
  %(prog)s logo.png

  # Filled shapes
  %(prog)s logo.png --no-invert

  # Adjust quality
  %(prog)s icon.png -t 150 -s 1.0

  # Batch convert
  %(prog)s folder/*.png

  # Custom output
  %(prog)s image.png -o vectors/output.svg

Default behavior: Inverts colors and uses white fill (best for white line art on black backgrounds)
        """
    )

    parser.add_argument('input', nargs='+', help='Input PNG file(s)')
    parser.add_argument('-o', '--output', help='Output SVG file (single file only)')
    parser.add_argument('-t', '--threshold', type=int, default=128,
                        help='Brightness threshold for binary conversion (0-255, default: 128)')
    parser.add_argument('-s', '--smoothing', type=float, default=1.0,
                        help='Corner smoothing (0.0-1.3, default: 1.0, higher = smoother)')
    parser.add_argument('--no-invert', action='store_true',
                        help='Disable automatic color inversion (enabled by default)')
    parser.add_argument('--black-fill', action='store_true',
                        help='Use black fill instead of white (white is default)')

    args = parser.parse_args()

    # Validate smoothing range
    if not 0.0 <= args.smoothing <= 1.3:
        print("Warning: smoothing should be between 0.0 and 1.3", file=sys.stderr)

    # Validate threshold range
    if not 0 <= args.threshold <= 255:
        print("Error: threshold must be between 0 and 255", file=sys.stderr)
        sys.exit(1)

    # Check if output is specified with multiple inputs
    if args.output and len(args.input) > 1:
        print("Error: Cannot specify output file with multiple inputs", file=sys.stderr)
        sys.exit(1)

    # Process files
    try:
        # Set defaults: invert=True, white_fill=True (unless overridden)
        invert = not args.no_invert
        white_fill = not args.black_fill

        for input_file in args.input:
            convert_png_to_svg(
                input_file,
                args.output if len(args.input) == 1 else None,
                args.threshold,
                args.smoothing,
                invert,
                white_fill
            )

        print(f"\n✓ Converted {len(args.input)} file(s) successfully")

    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
