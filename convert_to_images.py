"""
Convert HTML greeting cards to images (PNG format)
Requires: pillow, selenium, and a webdriver (Chrome)
Install with: pip install pillow selenium webdriver-manager
"""

import os
import time
from pathlib import Path

# Try importing required libraries
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from webdriver_manager.chrome import ChromeDriverManager
    from selenium.webdriver.chrome.service import Service
    from PIL import Image
    import io
except ImportError as e:
    print(f"Missing required library: {e}")
    print("\nInstall required libraries with:")
    print("pip install pillow selenium webdriver-manager")
    exit(1)

def convert_html_to_image(html_file, output_image):
    """Convert HTML file to PNG image using Selenium"""
    
    # Get absolute path
    html_path = Path(html_file).resolve()
    file_url = f"file:///{html_path}".replace("\\", "/")
    
    print(f"Converting: {html_file}")
    print(f"URL: {file_url}")
    
    # Setup Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    # Initialize Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        # Load the HTML file
        driver.get(file_url)
        
        # Wait for animations to complete
        time.sleep(3)
        
        # Get the card container dimensions
        card = driver.find_element(By.CLASS_NAME, "card")
        
        # Take screenshot of entire page
        screenshot = driver.get_screenshot_as_png()
        
        # Save the screenshot
        with open(output_image, "wb") as f:
            f.write(screenshot)
        
        print(f"✅ Successfully saved: {output_image}")
        print(f"   Image size: {len(screenshot)} bytes\n")
        
    except Exception as e:
        print(f"❌ Error converting {html_file}: {e}\n")
    finally:
        driver.quit()

def main():
    """Main function to convert all greeting cards"""
    
    base_dir = Path(__file__).parent
    
    # List of HTML files to convert
    files_to_convert = [
        ("Brunda_Professional_Recognition.html", "Brunda_Greeting_Card.png"),
        ("Shirsha_Professional_Recognition.html", "Shirsha_Greeting_Card.png"),
    ]
    
    print("=" * 60)
    print("HTML to Image Converter - Greeting Cards")
    print("=" * 60 + "\n")
    
    for html_file, output_file in files_to_convert:
        html_path = base_dir / html_file
        output_path = base_dir / output_file
        
        if html_path.exists():
            convert_html_to_image(str(html_path), str(output_path))
        else:
            print(f"❌ File not found: {html_path}\n")
    
    print("=" * 60)
    print("Conversion complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
