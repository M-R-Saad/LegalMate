import os
import time
import re
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import requests

def sanitize_filename(filename):
    """Remove invalid characters from filename"""
    # Remove or replace invalid characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    # Remove leading/trailing spaces and dots
    filename = filename.strip('. ')
    # Limit length
    if len(filename) > 200:
        filename = filename[:200]
    return filename

def download_acts_from_volume(volume_url, output_folder, max_acts=None):
    """
    Download acts from a volume page as PDFs using Playwright
    
    Args:
        volume_url: URL like http://bdlaws.minlaw.gov.bd/volume-1.html
        output_folder: Folder to save PDFs
        max_acts: Maximum number of acts to download (None = all acts)
    """
    
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    print(f"Fetching volume page: {volume_url}")
    
    try:
        # First, get all the act links from the volume page using requests
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(volume_url, headers=headers, timeout=30)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract act links
        act_links = []
        act_titles = []
        
        # Look for all links containing 'act-' followed by numbers
        for link in soup.find_all('a', href=True):
            href = link['href']
            if re.search(r'act-\d+\.html', href):
                # Construct full URL
                if not href.startswith('http'):
                    base_url = 'http://bdlaws.minlaw.gov.bd/'
                    full_url = base_url + href if not href.startswith('/') else base_url + href[1:]
                else:
                    full_url = href
                
                if full_url not in act_links:  # Avoid duplicates
                    act_links.append(full_url)
                    # Get title from link text or use act number
                    title = link.get_text(strip=True) or f"Act_{href.split('-')[-1].replace('.html', '')}"
                    act_titles.append(title)
        
        # Limit number of acts if specified
        if max_acts:
            act_links = act_links[:max_acts]
            act_titles = act_titles[:max_acts]
        
        print(f"Found {len(act_links)} acts to download")
        
        if not act_links:
            print("No acts found. Please check the volume URL.")
            return
        
        # Now use Playwright to download PDFs
        successful_downloads = 0
        failed_downloads = []
        
        with sync_playwright() as p:
            # Launch browser in headless mode
            browser = p.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            
            for i, (act_url, act_title) in enumerate(zip(act_links, act_titles), 1):
                try:
                    print(f"\n[{i}/{len(act_links)}] Processing: {act_title}")
                    print(f"  URL: {act_url}")
                    
                    # Extract act ID for the details page
                    act_id = act_url.split('-')[-1].replace('.html', '')
                    details_url = f'http://bdlaws.minlaw.gov.bd/act-details-{act_id}.html'
                    
                    # Go directly to the act-details page (full act view)
                    print(f"  Loading full act view...")
                    page.goto(details_url, wait_until='networkidle', timeout=60000)
                    time.sleep(1)
                    
                    # Extract the act name from the page
                    try:
                        # Try to get the title from the page
                        page_title = page.title()
                        if page_title and page_title != "Bangladesh Legal Acts":
                            act_name = page_title.strip()
                        else:
                            # Try to find the act name in the content
                            act_name = act_title
                    except:
                        act_name = act_title
                    
                    # Generate safe filename with act number and name
                    # Format: act_{number}_{name}.pdf
                    safe_name = sanitize_filename(act_name)
                    pdf_filename = os.path.join(output_folder, f"ACT_{act_id}_{safe_name}.pdf")
                    
                    # Make sure filename is unique
                    counter = 1
                    original_filename = pdf_filename
                    while os.path.exists(pdf_filename):
                        name, ext = os.path.splitext(original_filename)
                        pdf_filename = f"{name}_{counter}{ext}"
                        counter += 1
                    
                    # Generate PDF
                    print(f"  Generating PDF...")
                    page.pdf(
                        path=pdf_filename,
                        format='A4',
                        print_background=True,
                        margin={'top': '1cm', 'right': '1cm', 'bottom': '1cm', 'left': '1cm'}
                    )
                    
                    file_size = os.path.getsize(pdf_filename) / 1024  # Size in KB
                    print(f"  ✓ Saved: {os.path.basename(pdf_filename)} ({file_size:.1f} KB)")
                    successful_downloads += 1
                    
                    # Be respectful - add delay between requests
                    time.sleep(2)
                    
                except Exception as e:
                    print(f"  ✗ Error: {e}")
                    failed_downloads.append((act_title, str(e)))
                    continue
            
            # Cleanup
            browser.close()
        
        print(f"\n{'='*70}")
        print(f"Download complete!")
        print(f"Successfully downloaded: {successful_downloads}/{len(act_links)} acts")
        
        if failed_downloads:
            print(f"Failed downloads: {len(failed_downloads)}")
            print("\nFailed acts:")
            for title, error in failed_downloads[:5]:  # Show first 5
                print(f"  - {title}")
                print(f"    Error: {error[:100]}")
        
        print(f"\nPDFs saved to: {os.path.abspath(output_folder)}")
        
    except Exception as e:
        print(f"Error accessing volume page: {e}")
        import traceback
        traceback.print_exc()

def main():
    """Main function to run the scraper"""
    
    # Configuration
    VOLUME_URL = "http://bdlaws.minlaw.gov.bd/volume-2.html"  # Change this to your target volume
    OUTPUT_FOLDER = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site\\V02_Act No. III of 1872 to Act No. II of 1882"  # Change this to your desired folder
    MAX_ACTS = None  # Set to a number to limit downloads (e.g., 5 for testing), or None for all acts
    
    print("=" * 70)
    print("Bangladesh Laws PDF Scraper")
    print("=" * 70)
    print("Using Playwright for PDF generation")
    if MAX_ACTS:
        print(f"Will download maximum of {MAX_ACTS} acts")
    else:
        print("Will download ALL acts from the volume")
    print()
    
    # Download acts
    download_acts_from_volume(VOLUME_URL, OUTPUT_FOLDER, max_acts=MAX_ACTS)

if __name__ == "__main__":
    main()