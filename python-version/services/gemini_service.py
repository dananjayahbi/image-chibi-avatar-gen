import os
from google import genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

PROMPT = "16-bit pixel art, chibi character, cute, simplified, distinct facial features, white background."
MODEL_NAME = "gemini-2.0-flash-exp-image-generation"


def generate_chibi_pixel_art(base64_image: str, mime_type: str) -> str:
    """
    Generate chibi pixel art using Gemini 2.5 Flash Image model.
    
    Args:
        base64_image: Base64 encoded image data (with or without data URI prefix)
        mime_type: MIME type of the source image (e.g., 'image/png')
    
    Returns:
        Base64 encoded pixel art image with data URI prefix
    
    Raises:
        Exception: If generation fails or no image is returned
    """
    # Get API key from environment
    api_key = os.getenv('API_KEY') or os.getenv('GOOGLE_API_KEY')
    if not api_key:
        raise Exception("API_KEY not found in environment variables. Please create a .env file with your API key.")
    
    # Initialize Gemini client
    client = genai.Client(api_key=api_key)
    
    # Strip data URI prefix if present
    if ',' in base64_image:
        base64_data = base64_image.split(',')[1]
    else:
        base64_data = base64_image
    
    try:
        # Generate content using Gemini API
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents={
                "parts": [
                    {
                        "inline_data": {
                            "mime_type": mime_type,
                            "data": base64_data
                        }
                    },
                    {
                        "text": PROMPT
                    }
                ]
            }
        )
        
        # Extract image from response
        if not response.candidates:
            raise Exception("No response generated from the model.")
        
        candidate = response.candidates[0]
        
        for part in candidate.content.parts:
            if hasattr(part, 'inline_data') and part.inline_data:
                # Return image as data URI
                return f"data:image/png;base64,{part.inline_data.data}"
        
        raise Exception("The model did not return an image part.")
        
    except Exception as e:
        print(f"Gemini Generation Error: {e}")
        raise Exception(f"Failed to generate image: {str(e)}")
