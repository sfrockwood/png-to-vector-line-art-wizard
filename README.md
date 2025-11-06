# PNG to SVG Converter

Convert PNG images with line art to clean SVG vector format, perfect for Figma and other design tools.

## Features

- ✨ Converts PNG/JPG/BMP to SVG vectors
- 🎨 Two modes: **Line Art** (default) or **Filled Shapes**
- 🔧 Adjustable quality settings (threshold & smoothing)
- 📦 Batch processing support
- 🚀 Simple command-line interface
- 💯 Handles transparency properly

## Quick Start

### Installation

**macOS:**
```bash
# Install potrace
brew install potrace

# Clone and setup
git clone <your-repo-url>
cd png_to_vector
./setup.sh
```

**Linux (Ubuntu/Debian):**
```bash
# Install potrace
sudo apt-get install potrace

# Clone and setup
git clone <your-repo-url>
cd png_to_vector
./setup.sh
```

### Basic Usage

```bash
# Activate environment
source venv/bin/activate

# Convert to white line art (default)
python png_to_svg.py image.png

# Convert to filled shapes
python png_to_svg.py image.png --no-invert

# Batch convert
python png_to_svg.py folder/*.png
```

## Output Modes

### Line Art Mode (Default)
Perfect for images with **white lines on black backgrounds**.

```bash
python png_to_svg.py duck-boat.png
```

**Best for:**
- Line illustrations
- Wireframes
- Technical drawings
- White line art on dark backgrounds

### Filled Mode
For images where you want **solid filled shapes**.

```bash
python png_to_svg.py logo.png --no-invert
```

**Best for:**
- Logos
- Icons
- Silhouettes
- Solid shapes

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-o, --output` | Output file path | Same as input with .svg |
| `-t, --threshold` | Brightness threshold (0-255) | 128 |
| `-s, --smoothing` | Corner smoothing (0.0-1.3) | 1.0 |
| `--no-invert` | Disable color inversion | Enabled |
| `--black-fill` | Use black fill instead of white | White |

## Examples

### Adjust Quality

```bash
# More detail (lower threshold)
python png_to_svg.py image.png -t 100

# Less noise (higher threshold)
python png_to_svg.py image.png -t 180

# Smoother curves
python png_to_svg.py image.png -s 1.2

# Sharper corners
python png_to_svg.py image.png -s 0.5
```

### Batch Processing

```bash
# Convert all PNGs in a directory
python png_to_svg.py /path/to/images/*.png

# Convert to specific output folder
for file in input/*.png; do
  name=$(basename "$file" .png)
  python png_to_svg.py "$file" -o "output/${name}.svg"
done
```

### Custom Output

```bash
# Specify output location
python png_to_svg.py input.png -o output/vector.svg

# Multiple options combined
python png_to_svg.py logo.png -t 150 -s 0.8 -o vectors/logo.svg
```

## Tips for Best Results

### ✅ Works Great With:
- High contrast images (black & white)
- Logos and icons
- Line drawings with solid backgrounds
- Technical illustrations
- Wireframes

### ⚠️ Limited Support For:
- Photos or gradients
- Very light/faint lines
- Complex color images
- Low contrast images

### Pro Tips:
1. **Start with defaults** - they work well for most cases
2. **Adjust threshold** if losing detail or getting noise
3. **Use --no-invert** for filled shapes instead of lines
4. **Higher resolution input** = better vector output
5. **Test on one image** before batch converting

## Using in Figma

1. Open Figma
2. File → Import
3. Select your SVG file
4. Done! Fully editable vector paths

## Troubleshooting

**"potrace: command not found"**
```bash
# macOS
brew install potrace

# Ubuntu/Debian
sudo apt-get install potrace
```

**"No module named 'PIL'"**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Output is all white/all black**
- Try toggling `--no-invert` flag
- Check if your image has sufficient contrast
- Adjust threshold with `-t`

**Output is too noisy**
```bash
python png_to_svg.py image.png -t 180  # Higher threshold
```

**Output is too simplified**
```bash
python png_to_svg.py image.png -t 80   # Lower threshold
```

## How It Works

1. **Preprocesses** the image (grayscale, threshold, optional inversion)
2. **Traces** bitmap to vector paths using Potrace
3. **Outputs** clean SVG with customizable fill colors

## Requirements

- Python 3.7+
- Potrace
- Pillow (PIL)

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use in your projects!

## Credits

Built with:
- [Potrace](http://potrace.sourceforge.net/) by Peter Selinger
- [Pillow](https://python-pillow.org/) for image processing

---

**Need help?** Open an issue on GitHub!
