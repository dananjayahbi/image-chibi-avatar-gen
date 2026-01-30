# Chibi Pixelize - Python Version

Turn your everyday photos into stunning 16-bit chibi masterpieces with the power of AI using Gemini 2.5 Flash Image model.

## Features

- Upload images in various formats (PNG, JPG, GIF, BMP)
- Generate pixel art chibi characters using Gemini 2.5
- Save generated pixel art
- Clean and intuitive tkinter GUI

## Prerequisites

- Python 3.8 or higher
- Google API Key with access to Gemini 2.5 Flash Image model

## Setup Instructions

### 1. Create Virtual Environment

```bash
# Navigate to the python-version directory
cd python-version

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file in the `python-version` directory with your Google API key:

```
API_KEY=your_google_api_key_here
```

Or set it as an environment variable:

```bash
# Windows
set API_KEY=your_google_api_key_here

# macOS/Linux
export API_KEY=your_google_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

## Usage

1. Click "📤 Click to upload photo" to select an image
2. Click "⚡ Generate Pixel Art" to create the chibi pixel art
3. Wait for the generation to complete
4. Click "💾 Save" to save the generated pixel art
5. Click "🗑️" on the source image to reset and start over

## Project Structure

```
python-version/
├── app.py                  # Main application with tkinter GUI
├── services/
│   ├── __init__.py
│   └── gemini_service.py   # Gemini API integration
├── requirements.txt        # Python dependencies
├── .env                    # API key configuration (create this)
└── README.md              # This file
```

## Dependencies

- **google-genai**: Google Generative AI SDK for Gemini API
- **Pillow**: Image processing library
- **python-dotenv**: Environment variable management
- **tkinter**: GUI library (included with Python)

## Troubleshooting

### API Key Issues
- Ensure your API key is correctly set in the `.env` file
- Verify your API key has access to the Gemini 2.5 Flash Image model

### Image Loading Issues
- Ensure the image file is not corrupted
- Try with different image formats

### Generation Errors
- Check your internet connection
- Verify API quota and limits
- Check the console for detailed error messages

## Notes

- The application uses threading to prevent UI freezing during generation
- Generated images are in PNG format
- The prompt used is: "16-bit pixel art, chibi character, cute, simplified, distinct facial features, white background."

## License

This is a reference implementation for educational purposes.

© 2026 Chibi Pixelize • Powered by Gemini 2.5
