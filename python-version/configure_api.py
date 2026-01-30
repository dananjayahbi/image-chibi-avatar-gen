#!/usr/bin/env python3
"""
Helper script to set up .env file with API key
"""
import os
import sys


def main():
    print("=" * 50)
    print("Chibi Pixelize - .env Configuration")
    print("=" * 50)
    print()
    
    env_file = ".env"
    
    if os.path.exists(env_file):
        print(f"✓ {env_file} already exists")
        response = input("Do you want to update it? (y/n): ").lower()
        if response != 'y':
            print("Skipping configuration.")
            return
    
    print()
    print("Please enter your Google API Key for Gemini API:")
    print("(You can get one from: https://aistudio.google.com/apikey)")
    print()
    
    api_key = input("API Key: ").strip()
    
    if not api_key:
        print("Error: API Key cannot be empty!")
        sys.exit(1)
    
    # Write to .env file
    with open(env_file, 'w') as f:
        f.write(f"API_KEY={api_key}\n")
        f.write(f"GOOGLE_API_KEY={api_key}\n")
    
    print()
    print("=" * 50)
    print(f"✓ {env_file} created successfully!")
    print("=" * 50)
    print()
    print("You can now run the application with: python app.py")
    print()


if __name__ == "__main__":
    main()
