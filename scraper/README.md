# Bangladesh Laws PDF Scraper

This scraper downloads all acts from Bangladesh's legal database (bdlaws.minlaw.gov.bd) as PDF files.

## 📁 Files in This Directory

| File | Purpose |
|------|---------|
| **scraper.py** | Main scraper - downloads acts from a single volume |
| **scrape_volumes.py** | Multi-volume helper - easily download from multiple volumes |
| **create_volume_folders.py** | Auto-creates all 56 volume folders with correct naming |
| **README.md** | This documentation file |
| **QUICK_START.md** | Quick start guide with examples |
| **volume_reference.txt** | Auto-generated reference (created after running create_volume_folders.py) |

## Features

- ✅ Downloads all acts from specified volume(s)
- ✅ Automatically navigates to full act view
- ✅ Generates high-quality PDFs with descriptive filenames
- ✅ **Filename format**: `ACT_{number}_{name}.pdf`
- ✅ No external dependencies like wkhtmltopdf needed
- ✅ Progress tracking with success/failure reporting
- ✅ Automatic filename sanitization (special characters → underscores)
- ✅ Continues on errors and reports failed downloads

## Requirements

All dependencies are already installed:
- `playwright` - Browser automation and PDF generation
- `beautifulsoup4` - HTML parsing
- `requests` - HTTP requests

## Quick Start

### Step 1: Create Volume Folders (One-Time Setup)

```bash
python create_volume_folders.py
```

This creates all 56 volume folders with proper naming in:
`E:\Projects\LegalMate\BD Law Database\1_BDLaws_Site\`

### Step 2: Download Acts

**Option A: Multiple Volumes (Recommended)**

Edit `scrape_volumes.py`:
```python
VOLUMES_TO_SCRAPE = [3, 4, 5]  # Your desired volumes
MAX_ACTS = None  # None = all acts, or 5 for testing
```

Run:
```bash
python scrape_volumes.py
```

**Option B: Single Volume**

Edit `scraper.py`:
```python
VOLUME_URL = "http://bdlaws.minlaw.gov.bd/volume-3.html"
OUTPUT_FOLDER = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site\\V03_..."
MAX_ACTS = None
```

Run:
```bash
python scraper.py
```

## Configuration Examples
```

## Configuration Examples

### Download Volume 3 Only
Edit `scraper.py`:
```python
VOLUME_URL = "http://bdlaws.minlaw.gov.bd/volume-3.html"
OUTPUT_FOLDER = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site\\V03_Act No. IV  of 1882  to  Act No. III  of 1898"
MAX_ACTS = None
```

### Download Multiple Volumes (3, 4, 5)
Edit `scrape_volumes.py`:
```python
VOLUMES_TO_SCRAPE = [3, 4, 5]
MAX_ACTS = None
```

### Test Before Full Download
Set in either script:
```python
MAX_ACTS = 5  # Download only 5 acts for testing
```

### Download All Volumes
Edit `scrape_volumes.py`:
```python
VOLUMES_TO_SCRAPE = list(range(1, 57))  # All 56 volumes
MAX_ACTS = None
```

## Output Format

PDFs are saved with descriptive names:
```
ACT_1315_THE [___] WILLS AND INTESTACY REGULATION, 1799.pdf
ACT_1316_THE [___] CHARITABLE ENDOWMENTS PUBLIC BUILDINGS AND ESCHEATS REGULATION, 1810.pdf
```

Special characters (`*`, `[`, `]`, `/`, etc.) are automatically replaced with `_` for compatibility.

## Example Output

```
======================================================================
Bangladesh Laws PDF Scraper
======================================================================
Using Playwright for PDF generation
Will download ALL acts from the volume

Fetching volume page: http://bdlaws.minlaw.gov.bd/volume-1.html
Found 42 acts to download

[1/42] Processing: 1799
  URL: http://bdlaws.minlaw.gov.bd/act-1315.html
  Loading full act view...
  Generating PDF...
  ✓ Saved: ACT_1315_THE [___] WILLS AND INTESTACY REGULATION, 1799.pdf (146.6 KB)

[2/42] Processing: 1810
  URL: http://bdlaws.minlaw.gov.bd/act-1316.html
  Loading full act view...
  Generating PDF...
  ✓ Saved: ACT_1316_THE [___] CHARITABLE ENDOWMENTS PUBLIC BUILDINGS AND ESCHEATS REGULATION, 1810.pdf (183.7 KB)
...

======================================================================
Download complete!
Successfully downloaded: 42/42 acts

PDFs saved to: E:\Projects\LegalMate\BD Law Database\1_BDLaws_Site\V01_...
======================================================================
```

## Troubleshooting

### No acts found
- Check that the VOLUME_URL is correct
- Verify you're using a volume page URL (e.g., volume-1.html)
- Check `volume_reference.txt` for correct URLs

### Folder not found error
- Run `create_volume_folders.py` first to create all folders
- Verify the OUTPUT_FOLDER path matches an existing folder

### PDFs are empty or incomplete
- Check your internet connection
- The website might be slow - the scraper waits appropriately
- Try running again for failed acts (existing files are skipped)

### Error during download
- The scraper continues with other acts on errors
- Failed downloads are reported at the end
- You can re-run to retry failed acts

## Technical Details

- **Delay between requests**: 2 seconds (respectful to server)
- **Browser mode**: Headless (no visible browser window)
- **PDF format**: A4 with 1cm margins
- **Timeout**: 60 seconds per page load
- **Duplicate handling**: Skips existing files automatically
- **Filename format**: `ACT_{number}_{act_name}.pdf`
  - Example: `ACT_1315_THE [___] WILLS AND INTESTACY REGULATION, 1799.pdf`
  - Special characters like `*`, `[`, `]`, `/` are replaced with `_`

## Volume Reference

After running `create_volume_folders.py`, check `volume_reference.txt` for:
- All 56 volume folders
- Their corresponding URLs
- Year/act ranges

Example entry:
```
Folder: V03_Act No. IV of 1882 to Act No. III of 1898
URL: http://bdlaws.minlaw.gov.bd/volume-3.html
Description: Act No. IV of 1882 to Act No. III of 1898
```

## Need More Help?

See **QUICK_START.md** for detailed step-by-step instructions and common workflows.
