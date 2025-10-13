# Python Image Sorter

Sorting images with text in them and without text in them into different folders, using the [Pillow](https://python-pillow.org/) library in Python along with [Tesseract OCR](https://github.com/tesseract-ocr/tesseract).

## Features

- Automatically detects whether an image contains text.
- Sorts images with text and without text into separate directories.
- Uses Tesseract OCR for text detection.
- Processes images in batch from a specified folder.

**Note- Requirements mentioned in Requirements.txt**

## Installation

1. Clone the repository:

    ```bash
    git clone https://github.com/kanhaOmGM/python-image-sorter.git
    cd python-image-sorter
    ```

2. Install Python dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3. Install [Tesseract-OCR](https://github.com/tesseract-ocr/tesseract) on your system.

    - **Ubuntu:**
      ```bash
      sudo apt update
      sudo apt install tesseract-ocr
      ```
    - **Windows:**  
      Download the installer from [here](https://github.com/tesseract-ocr/tesseract/wiki) and add Tesseract to your system PATH.

## Usage

1. Place all images you want to sort into the `Screenshots` folder (or specify your own).
2. Run the script:

    ```bash
    python sort_images.py --input input_images --output output_folder
    ```

    This will create two folders inside `output_folder`:
    - `with_text/`: Images containing text
    - `without_text/`: Images without text

### Command-Line Options

- `--input`: Path to folder containing images to sort
- `--output`: Path to output folder (default: `sorted_images`)
- `--threshold`: (Optional) Minimum number of detected characters to consider as "having text"

## Example

```bash
python sort_images.py --input ./photos --output ./sorted_photos --threshold 5
```

## Configuration

If Tesseract is not in your PATH, you can set its path in the script:

```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'/usr/bin/tesseract'  # Update this path as needed
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

[MIT License](LICENSE)

## Credits

- [Pillow](https://python-pillow.org/)
- [Pytesseract](https://github.com/madmaze/pytesseract)
- [Tesseract-OCR](https://github.com/tesseract-ocr/tesseract)