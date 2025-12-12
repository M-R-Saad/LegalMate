# Bangladesh Laws Scraper - File Overview

## 📁 Directory Structure

```
E:\Projects\LegalMate\scraper\
├── scraper.py                     # Main scraper (single volume)
├── scrape_volumes.py              # Multi-volume helper
├── create_volume_folders.py       # Folder structure creator
├── README.md                      # Main documentation
└── QUICK_START.md                 # Quick start guide
```

## 🎯 What Each File Does

### `scraper.py`
**Purpose**: Downloads all acts from a single volume  
**When to use**: When you need fine control over downloading one volume  
**Edit**: `VOLUME_URL`, `OUTPUT_FOLDER`, `MAX_ACTS`

### `scrape_volumes.py`
**Purpose**: Easily download acts from multiple volumes  
**When to use**: Best for batch downloading (recommended)  
**Edit**: `VOLUMES_TO_SCRAPE`, `MAX_ACTS`

### `create_volume_folders.py`
**Purpose**: Auto-creates all 56 volume folders with correct naming  
**When to use**: Run once at the beginning  
**Creates**: 56 folders + `volume_reference.txt`

### `README.md`
**Purpose**: Complete documentation with examples and troubleshooting  
**When to use**: For detailed information

### `QUICK_START.md`
**Purpose**: Quick start guide with common workflows  
**When to use**: For step-by-step instructions

## 🚀 Typical Usage

1. **First time**: Run `create_volume_folders.py`
2. **Edit** `scrape_volumes.py` to choose volumes
3. **Run** `python scrape_volumes.py`
4. **Check** results in volume folders

## 📝 Generated Files

After running `create_volume_folders.py`:
- `volume_reference.txt` - Reference file with all volume URLs and folder names

After running scrapers:
- PDFs in volume folders with format: `ACT_{number}_{name}.pdf`

## 💡 Quick Tips

- Test first: Set `MAX_ACTS = 5` to download only 5 acts
- Check reference: Open `volume_reference.txt` for volume URLs
- Existing files: Scraper skips existing PDFs automatically
- Re-run safe: You can re-run scrapers to download missed acts
