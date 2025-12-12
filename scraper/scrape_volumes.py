"""
Helper script to easily scrape specific volumes

This script makes it easy to download acts from any volume by number.
Edit the VOLUMES list below to specify which volumes to scrape.
"""

import os
import sys

# Add the scraper directory to path
sys.path.insert(0, os.path.dirname(__file__))

from scraper import download_acts_from_volume

# Configuration
BASE_DIRECTORY = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site"

# Volume mappings (volume number -> folder name and URL)
VOLUME_INFO = {
    1: {"folder": "V01_Regulation V of 1799  to  Act No. I  of 1872", "url": "http://bdlaws.minlaw.gov.bd/volume-1.html"},
    2: {"folder": "V02_Act No. III  of 1872  to  Act No. II  of 1882", "url": "http://bdlaws.minlaw.gov.bd/volume-2.html"},
    3: {"folder": "V03_Act No. IV  of 1882  to  Act No. III  of 1898", "url": "http://bdlaws.minlaw.gov.bd/volume-3.html"},
    4: {"folder": "V04_Act No. V  of 1898  to  Act No. II  of 1899", "url": "http://bdlaws.minlaw.gov.bd/volume-4.html"},
    5: {"folder": "V05_Act No. IV  of 1899  to  Act No. V  of 1908", "url": "http://bdlaws.minlaw.gov.bd/volume-5.html"},
    6: {"folder": "V06_Act No. VI  of 1908  to  Act No. VI  of 1913", "url": "http://bdlaws.minlaw.gov.bd/volume-6.html"},
    7: {"folder": "V07_Act No. II  of 1914  to  Act No. XXVI  of 1925", "url": "http://bdlaws.minlaw.gov.bd/volume-7.html"},
    8: {"folder": "V08_Act No. XXXIX  of 1925  to  Act No. XIV  of 1936", "url": "http://bdlaws.minlaw.gov.bd/volume-8.html"},
    9: {"folder": "V09_Act No. I of 1937 to Ordinance No. VII of 1941", "url": "http://bdlaws.minlaw.gov.bd/volume-9.html"},
    10: {"folder": "V10_Bengal Act No. IV of 1942 to E. B. Act No. XXVIII of 1951", "url": "http://bdlaws.minlaw.gov.bd/volume-10.html"},
    # Add more as needed - check volume_reference.txt for complete list
}

def scrape_volume(volume_number, max_acts=None):
    """
    Scrape a specific volume by number
    
    Args:
        volume_number: Volume number (e.g., 1, 2, 3, etc.)
        max_acts: Maximum acts to download (None = all)
    """
    if volume_number not in VOLUME_INFO:
        print(f"Error: Volume {volume_number} not in mapping.")
        print(f"Available volumes: {sorted(VOLUME_INFO.keys())}")
        print("Check volume_reference.txt for the complete list.")
        return False
    
    info = VOLUME_INFO[volume_number]
    output_folder = os.path.join(BASE_DIRECTORY, info['folder'])
    volume_url = info['url']
    
    print("=" * 70)
    print(f"Scraping Volume {volume_number}")
    print("=" * 70)
    print(f"URL: {volume_url}")
    print(f"Output: {output_folder}")
    print()
    
    download_acts_from_volume(volume_url, output_folder, max_acts=max_acts)
    return True

def main():
    """Main function"""
    
    # =====================================================================
    # EDIT THIS SECTION TO CHOOSE WHICH VOLUMES TO SCRAPE
    # =====================================================================
    
    # Option 1: Scrape specific volumes
    VOLUMES_TO_SCRAPE = [6, 7, 8, 9, 10]  # Add volume numbers here, e.g., [3, 4, 5]
    
    # Option 2: Set a limit for testing (None = download all acts)
    MAX_ACTS = None  # Set to 5 for testing, None for all
    
    # =====================================================================
    
    print("=" * 70)
    print("Bangladesh Laws Multi-Volume Scraper")
    print("=" * 70)
    print(f"Volumes to scrape: {VOLUMES_TO_SCRAPE}")
    print(f"Max acts per volume: {'ALL' if MAX_ACTS is None else MAX_ACTS}")
    print()
    
    successful = 0
    failed = 0
    
    for vol_num in VOLUMES_TO_SCRAPE:
        try:
            if scrape_volume(vol_num, max_acts=MAX_ACTS):
                successful += 1
            else:
                failed += 1
        except Exception as e:
            print(f"\nError scraping volume {vol_num}: {e}")
            failed += 1
        
        print("\n")
    
    print("=" * 70)
    print("All volumes complete!")
    print(f"Successful: {successful}/{len(VOLUMES_TO_SCRAPE)}")
    if failed > 0:
        print(f"Failed: {failed}/{len(VOLUMES_TO_SCRAPE)}")
    print("=" * 70)

if __name__ == "__main__":
    main()
