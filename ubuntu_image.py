import os
import requests
from urllib.parse import urlparse
from hashlib import md5

# Directory to save fetched images
SAVE_DIR = "Fetched_Images"

def get_filename_from_url(url):
    """
    Extract filename from URL. If none, generate a default name.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        # Generate a unique name based on URL hash
        filename = f"{md5(url.encode()).hexdigest()}.jpg"
    return filename

def fetch_image(url):
    """
    Fetches an image from a URL and saves it to SAVE_DIR.
    Prevents duplicates and handles errors gracefully.
    """
    os.makedirs(SAVE_DIR, exist_ok=True)
    try:
        # Optional: add headers to mimic a browser request
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check content type to ensure it's an image
        if not response.headers.get("Content-Type", "").startswith("image"):
            print(f"✗ Skipping URL (not an image): {url}")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join(SAVE_DIR, filename)

        # Prevent overwriting duplicates
        if os.path.exists(filepath):
            print(f"⚠️ Duplicate found, skipping: {filename}")
            return

        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for URL '{url}': {e}")
    except Exception as e:
        print(f"✗ An error occurred for URL '{url}': {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs separated by commas: ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
