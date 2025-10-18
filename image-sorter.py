import pytesseract
import cv2
import shutil
from pathlib import Path

# Path to your Tesseract installation (important for Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Folder to organize (Downloads in this case)
Pic = Path(r"D:\Pictures\Screenshots")

# Target folders
TEXT_FOLDER = Pic / "Screenshots_With_Text"
OTHER_FOLDER = Pic / "Screenshots_Without_Text"
TEXT_FOLDER.mkdir(exist_ok=True)
OTHER_FOLDER.mkdir(exist_ok=True)

# Check if an image has text
def has_text(image_path):
    """Return True if image likely contains text."""
    img = cv2.imread(str(image_path))  # read image
    
    # Check if image was loaded successfully
    if img is None:
        return False 
    
    # Use pytesseract to extract text
    text = pytesseract.image_to_string(img)
    return len(text.strip()) >= 14

# Organize screenshots
def organize_screenshots():
    """Sort screenshots into text/non-text folders."""
    # Look for common screenshot extensions
    for img_path in Pic.glob("*.[pj][pn]g"): 
        print(f"Processing {img_path.name}...")
        if has_text(img_path):
            shutil.move(str(img_path), TEXT_FOLDER / img_path.name)
            print(" -> contains text")
        else:
            shutil.move(str(img_path), OTHER_FOLDER / img_path.name)
            print(" -> no text")

if __name__ == "__main__":
    organize_screenshots()
    print("\n -> All screenshots sorted successfully!")