try:
    from PIL import Image
except ImportError:
    import Image
import pytesseract

def extract_text_from_image(image_path):
    """
    Extracts text from an image file using pytesseract.
    """
    try:
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
    except Exception as e:
        return f"Error processing image: {e}"
