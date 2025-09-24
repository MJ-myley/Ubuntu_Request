import os
import requests
from urllib.parse import urlparse

# Define the directory where images will be saved
DOWNLOAD_DIRECTORY = "Fetched_Images"

def download_image_from_url(url: str):
    """
    Downloads an image from a given URL and saves it to the specified directory.
    """
    try:
        # Create the directory if it doesn't exist
        os.makedirs(DOWNLOAD_DIRECTORY, exist_ok=True)
    except OSError as e:
        print(f"Error: Could not create directory '{DOWNLOAD_DIRECTORY}': {e}")
        return

    # Extract the filename from the URL
    path = urlparse(url).path
    filename = os.path.basename(path)
    if not filename:
        print("Error: Could not determine a filename from the URL.")
        return

    filepath = os.path.join(DOWNLOAD_DIRECTORY, filename)

    try:
        # Send a GET request to the image URL
        print(f"Downloading from {url}...")
        response = requests.get(url, stream=True)

        # Check if the request was successful
        response.raise_for_status()

        # Save the image content to a file in binary mode
        with open(filepath, 'wb') as f:
            # Use iter_content for large files to avoid memory issues
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Success! Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        # Handle various network and HTTP errors
        print(f"Error during download: {e}")
    except IOError as e:
        # Handle errors related to file saving
        print(f"Error saving file: {e}")

if __name__ == "__main__":
    image_url = input("Please enter the image URL: ")
    download_image_from_url(image_url)
