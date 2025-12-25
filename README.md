# Advanced Mathematics Solving Engine

This is an advanced mathematics solving engine designed for secondary school and early tertiary level education. Its role is to solve mathematics problems accurately and present solutions using clear, structured, step-by-step explanations.

## Getting Started

### Prerequisites

Before you can run this project, you need to have the following installed:

*   Python 3.6+
*   Tesseract OCR engine

### Installing Tesseract

The OCR functionality of this application relies on the Tesseract OCR engine. You will need to install it on your system before running the application.

**On Debian/Ubuntu:**

```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**On macOS:**

```bash
brew install tesseract
```

**On Windows:**

You can download and run the installer from the [Tesseract at UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki) page.

### Installing Python Dependencies

Once you have Tesseract installed, you can install the required Python packages using pip:

```bash
pip install -r requirements.txt
```

You will also need to download the `spacy` English language model:

```bash
python3 -m spacy download en_core_web_sm
```

## Usage

To run the application, execute the `main.py` script:

```bash
python3 main.py
```
