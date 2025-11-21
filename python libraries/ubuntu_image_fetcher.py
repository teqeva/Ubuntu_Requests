import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("Ubuntu-Inspired Image Fetcher")
    print("The Wisdom of Ubuntu: 'I am because we are'\n")

    # Ask user for an image URL
    image_url = input("Enter the URL of the image you want to download: ").strip()

    # Validate URL
    if not image_url.startswith(("http://", "https://")):
        print("❌ Invalid URL. Please enter a full HTTP/HTTPS link.")
        return

    # Create directory for images
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Request the image
        response = requests.get(image_url, timeout=10)

        # Check for HTTP errors
        response.raise_for_status()

        # Extract filename from the URL
        parsed = urlparse(image_url)
        filename = os.path.basename(parsed.path)

        # If no filename, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        # Full path for saving
        filepath = os.path.join(folder, filename)

        # Save in binary mode
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully saved to: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ The URL provided is not valid.")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Check your internet connection or the URL.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the program
fetch_image()
