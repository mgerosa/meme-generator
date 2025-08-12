# Meme Generator

## Overview
Meme Generator is a Python-based application that allows users to create memes by combining images and quotes. It supports various quote file formats, including CSV, DOCX, PDF, and TXT, and provides a web interface for generating memes interactively.

The app features two main modes:
- **Random Mode:** Generates memes using a built-in database of images and quotes, selecting both at random.
- **Creator Mode:** Allows users to provide an image URL, a quote, and an author to generate a custom meme.

## Setup Instructions

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- pdftotext CLI utility, shipped with Xpdf (https://www.xpdfreader.com/)

### Installation
1. (Optional) Create and activate a virtual environment:
   ```pwsh
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```pwsh
   pip install -r requirements.txt
   ```

### Running the Program
To start the web application:
```pwsh
flask --app src/app.py run
```
The app will be available at `http://localhost:5000`.
On the web interface:
- Click **Random** to generate a meme using a random image and quote from the internal database.
- Click **Creator**, provide an image URL, a quote, and an author, and click **Create Meme!** to generate a custom meme.

## Submodules

### `src/app.py`
- **Role:** Main entry point for the web application. Sets up Flask routes and handles user interactions for meme generation.
- **Dependencies:** Flask, MemeEngine, QuoteEngine
- **Usage:** The web server can be started by running
```pwsh
flask --app src/app.py run
```

### `src/meme.py`
- **Role:** Script for generating memes from the command line. Can be used for batch meme creation.
- **Dependencies:** MemeEngine, QuoteEngine
- **Usage:** Import and use functions/classes for meme generation. The script can be run as standalone application as follows
```pwsh
python .\src\meme.py --path <path_to_image> --body <quote_message> --author <author_name>
```

### `src/MemeEngine`
- **Role:** Handles image manipulation and meme creation.
- **Dependencies:** Pillow (PIL)
- **Usage:**
  ```python
  from MemeEngine import MemeEngine
  meme = MemeEngine(output_dir)
  path = meme.make_meme(img_path, text, author)
  ```

### `src/QuoteEngine`
- **Role:** Handles ingestion of quotes from various file formats, including CSV, DOCX, PDF, and TXT.
- **Dependencies:** pandas, python-docx, pdftotext
- **Usage:**
  ```python
  from QuoteEngine import Ingestor
  quotes = Ingestor.parse(file_path)
  ```
