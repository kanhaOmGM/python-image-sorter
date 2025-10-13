# Screenshot Organizer

A Python script that automatically sorts screenshots into two folders based on whether they contain readable text using OCR (Optical Character Recognition).

## Features

-  Automatically detects text in screenshots using Tesseract OCR
-  Organizes screenshots into "With Text" and "Without Text" folders
-  Supports PNG and JPG image formats
-  Processes entire directories at once

## Prerequisites

### Required Software

1. **Python 3.7+**
2. **Tesseract OCR**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install to default location: `C:\Program Files\Tesseract-OCR\`

### Required Python Packages

```bash
pip install pytesseract opencv-python
```

## Installation

1. Clone or download this script
2. Install Tesseract OCR (see Prerequisites)
3. Install required Python packages:
   ```bash
   pip install pytesseract opencv-python
   ```
4. Update the `Pic` variable in the script to point to your screenshots folder

## Configuration

Edit these variables in the script:

```python
# Tesseract installation path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Your screenshots folder
Pic = Path(r"D:\Pictures\Screenshots")
```

## Usage

Simply run the script:

```bash
python screenshot_organizer.py
```

The script will:
1. Scan your screenshots folder for `.png` and `.jpg` files
2. Analyze each image for text content
3. Move screenshots to:
   - `Screenshots_With_Text/` - Images containing readable text (14+ characters)
   - `Screenshots_Without_Text/` - Images with no text or minimal text

## How It Works

1. **Text Detection**: Uses Tesseract OCR to extract text from images
2. **Text Threshold**: Images with 14 or more characters are considered "text screenshots"
3. **Organization**: Files are moved (not copied) to organized folders

### Text Threshold

The script uses a 14-character minimum to filter out OCR noise. You can adjust this in the `has_text()` function:

```python
return len(text.strip()) >= 14  # Change 14 to your preferred threshold
```

## Output Example

```
Processing screenshot_001.png...
 -> contains text
Processing screenshot_002.png...
 -> no text
Processing screenshot_003.png...
 -> contains text

 -> All screenshots sorted successfully!
```

## Folder Structure

```
D:\Pictures\Screenshots\
├── Screenshots_With_Text/
│   ├── screenshot_001.png
│   └── screenshot_003.png
├── Screenshots_Without_Text/
│   └── screenshot_002.png
└── screenshot_organizer.py
```

## Troubleshooting

### "Tesseract not found" Error
- Verify Tesseract is installed at `C:\Program Files\Tesseract-OCR\`
- Update `tesseract_cmd` path in the script if installed elsewhere

### Images Not Processing
- Check file permissions in your screenshots folder
- Ensure images are `.png` or `.jpg` format
- Verify images aren't corrupted

### False Positives/Negatives
- Adjust the character threshold (default: 14)
- Consider image quality and text clarity
- OCR works best with clear, high-contrast text

## Customization

### Add More File Formats

```python
for img_path in Pic.glob("*.[pj][pn]g"):  # Current
for img_path in Pic.glob("*.png") + Pic.glob("*.jpg") + Pic.glob("*.jpeg"):  # Extended
```

### Change Folder Names

```python
TEXT_FOLDER = Pic / "Your_Custom_Name"
OTHER_FOLDER = Pic / "Your_Other_Name"
```

### Copy Instead of Move

```python
shutil.copy(str(img_path), TEXT_FOLDER / img_path.name)  # Instead of shutil.move
```

## License

Free to use and modify for personal or commercial projects.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Acknowledgments

- Built with [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
- Uses [pytesseract](https://github.com/madmaze/pytesseract) Python wrapper
- Image processing via [OpenCV](https://opencv.org/)
