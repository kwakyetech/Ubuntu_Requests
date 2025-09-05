# Import the libraries we need
import requests  # For downloading from the internet
import os        # For working with files and folders
from urllib.parse import urlparse  # For working with URLs

def is_image_url(url):
    """Simple check: Does this URL look like an image?"""
    # List of common image file types
    image_types = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
    
    # Convert URL to lowercase and check if it ends with image extension
    url_lower = url.lower()
    for image_type in image_types:
        if url_lower.endswith(image_type):
            return True
    return False

def get_filename_from_url(url):
    """Get the filename from a URL (the part after the last /)"""
    # Parse the URL to get its parts
    parsed_url = urlparse(url)
    # Get the filename (everything after the last /)
    filename = os.path.basename(parsed_url.path)
    
    # If no filename found, create a default one
    if not filename or '.' not in filename:
        filename = "downloaded_image.jpg"
    
    return filename

def download_image(url):
    """Download a single image from a URL - simple and beginner-friendly!"""
    try:
        # Step 1: Check if the URL looks like an image
        if not is_image_url(url):
            print(f"✗ This doesn't look like an image URL: {url}")
            return False
        
        print(f"📥 Downloading: {url}")
        
        # Step 2: Try to download the image
        # We set a timeout so we don't wait forever
        response = requests.get(url, timeout=10)
        
        # Check if the download was successful (status code 200 = OK)
        response.raise_for_status()
        
        # Step 3: Create the folder to save images if it doesn't exist
        folder_name = "Fetched_Images"
        os.makedirs(folder_name, exist_ok=True)
        
        # Step 4: Figure out what to name the file
        filename = get_filename_from_url(url)
        filepath = os.path.join(folder_name, filename)
        
        # Step 5: If a file with the same name exists, add a number
        counter = 1
        original_filepath = filepath
        while os.path.exists(filepath):
            # Split filename into name and extension
            name_part = filename.split('.')[0]
            extension_part = '.' + filename.split('.')[-1]
            new_filename = f"{name_part}_{counter}{extension_part}"
            filepath = os.path.join(folder_name, new_filename)
            counter += 1
        
        # Step 6: Save the image to our computer
        with open(filepath, 'wb') as file:
            file.write(response.content)
        
        # Step 7: Tell the user we succeeded!
        print(f"✓ Success! Downloaded: {os.path.basename(filepath)}")
        print(f"✓ Saved to: {filepath}")
        return True
        
    except requests.exceptions.Timeout:
        print(f"✗ Download took too long (timeout): {url}")
        return False
    except requests.exceptions.ConnectionError:
        print(f"✗ Couldn't connect to the internet: {url}")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"✗ Website returned error {e.response.status_code}: {url}")
        return False
    except Exception as e:
        print(f"✗ Something went wrong: {e}")
        return False

def get_urls_from_user():
    """Ask the user for image URLs - keep it simple!"""
    print("\n📝 How to enter URLs:")
    print("   • For one image: just paste the URL")
    print("   • For multiple images: separate URLs with commas")
    print("   • Example: https://example.com/pic1.jpg, https://example.com/pic2.png\n")
    
    # Get input from user
    user_input = input("Please enter the image URL(s): ").strip()
    
    # If user didn't enter anything, return empty list
    if not user_input:
        return []
    
    # Check if user entered multiple URLs (separated by commas)
    if ',' in user_input:
        # Split by commas and clean up each URL
        urls = [url.strip() for url in user_input.split(',')]
        # Remove any empty URLs
        urls = [url for url in urls if url]
    else:
        # Just one URL
        urls = [user_input]
    
    return urls

def main():
    """Main function - this is where our program starts!"""
    # Welcome message
    print("🌍 Welcome to the Ubuntu Image Fetcher!")
    print("A simple tool for downloading images from the web")
    print("\n💭 Ubuntu philosophy: 'I am because we are'")
    print("Let's connect to the web community and collect some images!")
    
    # Get URLs from the user
    urls = get_urls_from_user()
    
    # Check if user actually entered any URLs
    if not urls:
        print("\n😊 No URLs entered. That's okay! Come back anytime.")
        return
    
    # Tell user what we're about to do
    if len(urls) == 1:
        print(f"\n🚀 Let's download 1 image!")
    else:
        print(f"\n🚀 Let's download {len(urls)} images!")
    
    print("-" * 40)
    
    # Keep track of how many downloads worked
    successful_downloads = 0
    
    # Try to download each image
    for i, url in enumerate(urls, 1):
        print(f"\n[Image {i} of {len(urls)}]")
        if download_image(url):
            successful_downloads += 1
    
    # Show final results
    print("\n" + "=" * 40)
    print("📊 FINAL RESULTS:")
    print(f"✅ Successfully downloaded: {successful_downloads}")
    print(f"❌ Failed to download: {len(urls) - successful_downloads}")
    
    if successful_downloads > 0:
        print(f"📁 Your images are saved in the 'Fetched_Images' folder!")
        print("\n🎉 Great job! You've successfully connected to the web community.")
        print("🤝 Ubuntu spirit: Through sharing, we grow together!")
    else:
        print("\n😔 No images were downloaded this time.")
        print("💡 Tip: Make sure your URLs end with .jpg, .png, .gif, etc.")
        print("🌟 Don't worry - every attempt teaches us something valuable!")

if __name__ == "__main__":
    main()