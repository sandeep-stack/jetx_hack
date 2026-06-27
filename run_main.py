import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

import re
import time
import mss
import pytesseract
from PIL import Image
import winsound

# Regex pattern to watch for

#PATTERN = re.compile(r"2\.\d+", re.IGNORECASE)

region = {
    "left": 310,
    "top": 333,
    "width": 579,
    "height": 295
}

print("Started:")

#PATTERN = re.compile(r"2\.\d+")

PATTERN = re.compile(r"\d{3}\.", re.IGNORECASE)

with mss.MSS() as sct:
    monitor = sct.monitors[1]  # Primary monitor

    while True:
        # Capture screen
        #screenshot = sct.grab(monitor)
        screenshot = sct.grab(region)

        # Convert to PIL image
        img = Image.frombytes(
            "RGB",
            screenshot.size,
            screenshot.rgb
        )

        # OCR
        text = pytesseract.image_to_string(img)

        # Search regex
        match = PATTERN.search(text)

        if match and match.group().count(".") == 1:
            print("_"*80)
            print(text)
            print("_"*80)
            #matched_text = match.group(0)
            #print(matched_text)
            winsound.Beep(2000, 400)
            #for i in range(0,3):
                # Beep (frequency, duration)

