# 🎨 Chibi Pixelize - Quick Start Guide

## ⚡ Quick Start (Windows)

### Option 1: Automated Setup (Recommended)

1. Double-click `setup.bat` to set up everything automatically
2. Create your `.env` file with API key (see below)
3. Double-click `run.bat` to start the application

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure API key (see below)

# 5. Run the application
python app.py
```

## 🔑 Configure API Key

### Method 1: Using the helper script
```bash
python configure_api.py
```

### Method 2: Manual configuration
1. Copy `.env.example` to `.env`
2. Edit `.env` and replace `your_google_api_key_here` with your actual API key

### Method 3: Environment variable
```bash
set API_KEY=your_google_api_key_here
python app.py
```

## 🌟 Get Your API Key

1. Visit: https://aistudio.google.com/apikey
2. Create a new API key
3. Copy it to your `.env` file

## 📦 What's Included

```
python-version/
├── app.py                    # Main GUI application
├── services/
│   ├── __init__.py
│   └── gemini_service.py     # Gemini API integration
├── requirements.txt          # Python dependencies
├── setup.bat                 # Automated setup (Windows)
├── run.bat                   # Quick run script (Windows)
├── configure_api.py          # API key configuration helper
├── .env.example              # Example environment file
├── .gitignore               # Git ignore file
└── README.md                # Full documentation
```

## 🚀 Usage

1. **Upload Image**: Click "📤 Click to upload photo"
2. **Generate**: Click "⚡ Generate Pixel Art"
3. **Wait**: The AI processes your image (takes a few seconds)
4. **Save**: Click "💾 Save" to download your pixel art
5. **Reset**: Click "🗑️" to start over with a new image

## 🎯 Features

- ✅ Upload various image formats (PNG, JPG, GIF, BMP)
- ✅ AI-powered pixel art generation using Gemini 2.5
- ✅ Real-time preview of source and generated images
- ✅ One-click save functionality
- ✅ Clean and intuitive interface
- ✅ Threading for smooth UI experience

## ⚠️ Troubleshooting

### "API_KEY not found"
→ Make sure you've created a `.env` file with your API key

### "No module named 'google'"
→ Run `pip install -r requirements.txt` in your activated venv

### "Failed to generate image"
→ Check your internet connection and API key validity

### Virtual environment not activating
→ Use `venv\Scripts\activate.bat` instead of `.ps1` if PowerShell has execution policy issues

## 📖 Full Documentation

For detailed information, see [README.md](README.md)

## 🎨 Prompt Used

The application uses this optimized prompt for pixel art generation:
```
16-bit pixel art, chibi character, cute, simplified, distinct facial features, white background.
```

## 💡 Tips

- Use clear, high-quality source images for best results
- Photos with distinct faces work best for chibi conversion
- The AI might take 5-15 seconds to generate
- Generated images are typically in PNG format

---

**© 2026 Chibi Pixelize • Powered by Gemini 2.5**
