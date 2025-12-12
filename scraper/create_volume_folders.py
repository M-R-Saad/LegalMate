import os
import re
import requests
from bs4 import BeautifulSoup

def sanitize_folder_name(name):
    """Remove invalid characters from folder name"""
    # Remove or replace invalid characters for folder names
    name = re.sub(r'[<>:"/\\|?*]', '_', name)
    # Remove leading/trailing spaces and dots
    name = name.strip('. ')
    return name

def create_volume_folders(base_directory, skip_volumes=None):
    """
    Create folders for all volumes from Bangladesh Laws website
    
    Args:
        base_directory: Base directory where volume folders will be created
        skip_volumes: List of volume numbers to skip (e.g., ['01', '02'])
    """
    
    if skip_volumes is None:
        skip_volumes = []
    
    # URL for the laws page
    laws_url = "http://bdlaws.minlaw.gov.bd/laws-of-bangladesh.html"
    
    print("=" * 70)
    print("Bangladesh Laws Volume Folder Creator")
    print("=" * 70)
    print(f"Base directory: {base_directory}")
    print(f"Fetching volume list from: {laws_url}\n")
    
    try:
        # Fetch the laws page
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(laws_url, headers=headers, timeout=30)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all volume links
        volume_data = []
        
        # Look for all links containing 'volume-' followed by numbers
        for link in soup.find_all('a', href=True):
            href = link['href']
            if re.search(r'volume-\d+\.html', href):
                # Extract volume number
                match = re.search(r'volume-(\d+)\.html', href)
                if match:
                    volume_num = match.group(1).zfill(2)  # Pad with zero (1 -> 01)
                    
                    # Get the description from the link text
                    description = link.get_text(strip=True)
                    
                    # If description is empty, try to find it from nearby text
                    if not description or description == "":
                        # Try parent element
                        parent = link.parent
                        if parent:
                            description = parent.get_text(strip=True)
                    
                    # Clean up the description
                    description = description.strip()
                    
                    # If we still don't have a good description, use a default
                    if not description or len(description) < 5:
                        description = f"Volume {int(volume_num)}"
                    
                    volume_data.append({
                        'number': volume_num,
                        'description': description,
                        'url': href
                    })
        
        # Remove duplicates based on volume number
        seen_volumes = set()
        unique_volumes = []
        for vol in volume_data:
            if vol['number'] not in seen_volumes:
                seen_volumes.add(vol['number'])
                unique_volumes.append(vol)
        
        # Sort by volume number
        unique_volumes.sort(key=lambda x: x['number'])
        
        print(f"Found {len(unique_volumes)} volumes\n")
        
        # Create folders
        created_folders = []
        skipped_folders = []
        
        for vol in unique_volumes:
            vol_num = vol['number']
            description = vol['description']
            
            # Check if this volume should be skipped
            if vol_num in skip_volumes:
                folder_name = f"V{vol_num}_{sanitize_folder_name(description)}"
                skipped_folders.append(folder_name)
                print(f"[SKIP] V{vol_num}: {description}")
                continue
            
            # Create folder name in the format: V{number}_{description}
            folder_name = f"V{vol_num}_{sanitize_folder_name(description)}"
            folder_path = os.path.join(base_directory, folder_name)
            
            try:
                # Create the folder if it doesn't exist
                if not os.path.exists(folder_path):
                    os.makedirs(folder_path)
                    print(f"[CREATE] V{vol_num}: {description}")
                    print(f"         Path: {folder_path}")
                    created_folders.append(folder_name)
                else:
                    print(f"[EXISTS] V{vol_num}: {description}")
                    skipped_folders.append(folder_name)
            except Exception as e:
                print(f"[ERROR] V{vol_num}: Could not create folder - {e}")
        
        # Summary
        print("\n" + "=" * 70)
        print("Summary:")
        print(f"  Total volumes found: {len(unique_volumes)}")
        print(f"  Folders created: {len(created_folders)}")
        print(f"  Folders skipped (already exist): {len(skipped_folders)}")
        print("=" * 70)
        
        if created_folders:
            print("\nCreated folders:")
            for folder in created_folders:
                print(f"  - {folder}")
        
        print(f"\nAll folders are in: {os.path.abspath(base_directory)}")
        
        # Generate a reference file with volume URLs
        print("\nGenerating volume_reference.txt with URLs...")
        ref_file = os.path.join(base_directory, "volume_reference.txt")
        with open(ref_file, 'w', encoding='utf-8') as f:
            f.write("Bangladesh Laws - Volume Reference\n")
            f.write("=" * 70 + "\n\n")
            for vol in unique_volumes:
                folder_name = f"V{vol['number']}_{sanitize_folder_name(vol['description'])}"
                url = vol['url']
                if not url.startswith('http'):
                    url = f"http://bdlaws.minlaw.gov.bd/{url}"
                f.write(f"Folder: {folder_name}\n")
                f.write(f"URL: {url}\n")
                f.write(f"Description: {vol['description']}\n")
                f.write("-" * 70 + "\n")
        
        print(f"✓ Reference file created: {ref_file}")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

def main():
    """Main function"""
    
    # Configuration
    BASE_DIRECTORY = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site"
    SKIP_VOLUMES = ['01', '02']  # Volumes to skip (already exist)
    
    # Create base directory if it doesn't exist
    os.makedirs(BASE_DIRECTORY, exist_ok=True)
    
    # Create volume folders
    create_volume_folders(BASE_DIRECTORY, skip_volumes=SKIP_VOLUMES)
    
    print("\n" + "=" * 70)
    print("Done! You can now update scraper.py with the appropriate folder paths.")
    print("=" * 70)

if __name__ == "__main__":
    main()
