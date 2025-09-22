import os
import requests
from urllib.parse import urlparse

def get_filename_from_url(url):
  """
  Extracts the filename from the URL
  If not found, generates a default filename
  """
  parsed_url = urlparse(url)
  filename = os.path.basename(parsed_url.path)
  if not filename:# If URL doesn't end with a filename
    filename = "fetched_image.jpg"
  return filename

def fetch_image(url):
  """
  Fetches an image from the given url and saves it to Fetched-Images directory.
  Handles errors gracefully.
  """
  #create directory if it doesnt exist
  os.makedirs("Fetched_Images", exist_ok=True)

  try:
    response = requests.get(url, timeout=10)
    response.raise_for_status() #Raises HTTPError for bad responses

    filename = get_filename_from_url(url)
    filepath = os.path.join("Fetched_Images", filename)

    #save the image in binary mode
    with open(filepath, "wb") as f:
      f.write(response.content)
    print(f"Image saved sucessfuly as '{filepath}")
  except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occured: {http_err}")
  except requests.exceptions.ConnectionError:
    print(f"Connection error: Please check your internet connection or URL")
  except requests.exceptions.Timeout:
    print(f"Requests timed out. Try again later")
  except requests.exceptions.RequestException as err:
    print(f"An error occured: {err}")
def main():
  url = input("Enter the URL of the image to fetch: ").strip()
  if url:
    fetch_image(url)
  else:
    print("No url provided. Exiting...")

if __name__  =="__main__":
  main()
