# Ubuntu Image Fetcher 🌍

*"I am because we are" - Ubuntu Philosophy*

A Python tool that embodies the Ubuntu spirit of community and sharing by respectfully connecting to the global web community to fetch and organize images.

## 🎯 Project Overview

The Ubuntu Image Fetcher is more than just a download tool—it's a manifestation of Ubuntu principles:
- **Community**: Connects to the wider web community
- **Respect**: Handles errors gracefully and implements safety measures
- **Sharing**: Organizes fetched images for later sharing
- **Practicality**: Creates a tool that serves real needs

## ✨ Features - Beginner Friendly!

### Simple & Easy to Use
- 📥 Download images from URLs with clear, step-by-step process
- 📁 Automatic folder creation (`Fetched_Images/`) - no setup needed!
- 🔄 Multiple URL support (just separate with commas)
- 😊 Friendly error messages that actually help
- 📝 Clear instructions and examples

### Smart Features (Behind the Scenes)
- 🔍 **URL Validation**: Checks if URLs look like images (.jpg, .png, etc.)
- 🏷️ **Smart Naming**: Automatically handles duplicate filenames
- ⚡ **Timeout Protection**: Won't hang on slow connections (10 second limit)
- 🛡️ **Error Handling**: Graceful handling of network issues
- 📊 **Progress Tracking**: Shows you exactly what's happening

## 🚀 Installation

### Prerequisites
- Python 3.6 or higher
- `requests` library

### Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/Ubuntu_Requests.git
   cd Ubuntu_Requests
   ```

2. Install required dependencies:
   ```bash
   pip install requests
   ```

3. Run the script:
   ```bash
   python ubuntu_image_fetcher.py
   ```

## 📖 Usage

### How It Looks When You Run It
```
🌍 Welcome to the Ubuntu Image Fetcher!
A simple tool for downloading images from the web

💭 Ubuntu philosophy: 'I am because we are'
Let's connect to the web community and collect some images!

📝 How to enter URLs:
   • For one image: just paste the URL
   • For multiple images: separate URLs with commas
   • Example: https://example.com/pic1.jpg, https://example.com/pic2.png

Please enter the image URL(s): https://example.com/ubuntu-wallpaper.jpg
```

### Multiple Images (Comma-Separated)
```
Please enter the image URL(s): https://example.com/image1.jpg, https://example.com/image2.png
```

### Example Output
```
🚀 Let's download 2 images!
----------------------------------------

[Image 1 of 2]
📥 Downloading: https://example.com/ubuntu-wallpaper.jpg
✓ Success! Downloaded: ubuntu-wallpaper.jpg
✓ Saved to: Fetched_Images/ubuntu-wallpaper.jpg

[Image 2 of 2]
📥 Downloading: https://example.com/nature.png
✓ Success! Downloaded: nature.png
✓ Saved to: Fetched_Images/nature.png

========================================
📊 FINAL RESULTS:
✅ Successfully downloaded: 2
❌ Failed to download: 0
📁 Your images are saved in the 'Fetched_Images' folder!

🎉 Great job! You've successfully connected to the web community.
🤝 Ubuntu spirit: Through sharing, we grow together!
```

## 🛡️ Security Features

### URL Validation
- Checks for proper URL format and scheme
- Validates common image file extensions
- Prevents malicious or malformed URLs

### Content Security
- **Content-Type Verification**: Ensures response is actually an image
- **Size Limits**: Prevents downloading files larger than 50MB
- **Timeout Protection**: 10-second timeout prevents hanging
- **User-Agent Header**: Identifies the tool respectfully

### File Safety
- **Duplicate Detection**: MD5 hashing prevents duplicate downloads
- **Filename Conflicts**: Automatic renaming (e.g., `image_1.jpg`, `image_2.jpg`)
- **Directory Safety**: Uses `exist_ok=True` for safe directory creation

## 📁 Project Structure

```
Ubuntu_Requests/
├── ubuntu_image_fetcher.py    # Main script
├── README.md                  # This documentation
├── Fetched_Images/           # Created automatically
│   ├── image1.jpg           # Downloaded images
│   ├── image2.png
│   └── ...
└── .vscode/
    └── settings.json
```

## 🔧 How It Works (Simple Explanation)

### Main Functions (Beginner-Friendly)

- `is_image_url(url)`: Checks if a URL ends with common image types (.jpg, .png, etc.)
- `get_filename_from_url(url)`: Gets the filename from a URL (the part after the last /)
- `download_image(url)`: Downloads one image with clear step-by-step process
- `get_urls_from_user()`: Asks the user for URLs in a friendly way
- `main()`: The main function that runs everything

### Error Handling (User-Friendly Messages)
- **Timeout**: "Download took too long" - when connection is slow
- **Connection**: "Couldn't connect to the internet" - when network is down
- **HTTP Errors**: "Website returned error 404" - when page doesn't exist
- **Invalid URLs**: "This doesn't look like an image URL" - when URL format is wrong
- **General Errors**: "Something went wrong" - for unexpected issues

## 🌟 Ubuntu Principles in Code

1. **Community** 🤝
   - Connects respectfully to web resources
   - Uses appropriate User-Agent headers
   - Handles multiple URLs for batch processing

2. **Respect** 🙏
   - Implements comprehensive error handling
   - Respects server resources with timeouts
   - Validates content before processing

3. **Sharing** 📤
   - Organizes images in a dedicated directory
   - Prevents duplicates to avoid waste
   - Clear progress reporting and summaries

4. **Practicality** 🛠️
   - Solves real-world image collection needs
   - Handles edge cases and conflicts
   - Provides meaningful feedback to users

## 🧪 Testing

Test the script with various scenarios:

```bash
# Test with valid image URLs
python ubuntu_image_fetcher.py
# Enter: https://httpbin.org/image/jpeg

# Test with multiple URLs
# Enter: https://httpbin.org/image/jpeg, https://httpbin.org/image/png

# Test error handling
# Enter: https://httpbin.org/status/404
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. Remember to:
- Follow the Ubuntu principles of respect and community
- Add appropriate error handling
- Include tests for new features
- Update documentation

## 📜 License

This project is created for educational purposes as part of a Python assignment. Feel free to use and modify according to your needs.

## 🙏 Acknowledgments

- Inspired by Ubuntu philosophy: "I am because we are"
- Built with Python's `requests` library
- Created as part of PLP Python Assignment Week 6

---

*"A person is a person through other persons." - Ubuntu philosophy*

Your program connects you to the work of others across the web, embodying the spirit of Ubuntu in every download.