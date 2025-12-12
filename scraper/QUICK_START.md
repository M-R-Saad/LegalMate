# Quick Start Guide - Bangladesh Laws Scraper

## 🚀 Three Easy Steps

### Step 1: Create All Volume Folders
Run this once to automatically create all 56 volume folders:

```bash
python create_volume_folders.py
```

This will:
- Create folders V01 through V56 in your base directory
- Generate `volume_reference.txt` with all URLs
- Skip folders that already exist (V01, V02)

**Output example:**
```
E:\Projects\LegalMate\BD Law Database\1_BDLaws_Site\
  ├── V01_Regulation V of 1799 to Act No. I of 1872/
  ├── V02_Act No. III of 1872 to Act No. II of 1882/
  ├── V03_Act No. IV of 1882 to Act No. III of 1898/
  └── ... (54 more folders)
```

---

### Step 2: Download Acts from Volumes

**Option A: Easy Multi-Volume Scraper (Recommended)**

Edit `scrape_volumes.py`:
```python
VOLUMES_TO_SCRAPE = [3, 4, 5]  # Which volumes to download
MAX_ACTS = None  # None = all acts, or 5 for testing
```

Then run:
```bash
python scrape_volumes.py
```

**Option B: Manual Single Volume**

Edit `scraper.py` and set:
```python
VOLUME_URL = "http://bdlaws.minlaw.gov.bd/volume-3.html"
OUTPUT_FOLDER = "E:\\Projects\\LegalMate\\BD Law Database\\1_BDLaws_Site\\V03_..."
MAX_ACTS = None
```

Then run:
```bash
python scraper.py
```

---

### Step 3: Check Results

PDFs will be saved with descriptive names:
```
ACT_1315_THE [___] WILLS AND INTESTACY REGULATION, 1799.pdf
ACT_1316_THE [___] CHARITABLE ENDOWMENTS PUBLIC BUILDINGS AND ESCHEATS REGULATION, 1810.pdf
```

---

## 📁 Available Tools

| Tool | Purpose | When to Use |
|------|---------|-------------|
| `create_volume_folders.py` | Create all 56 volume folders | Run once at the start |
| `scrape_volumes.py` | Download multiple volumes easily | Best for batch downloading |
| `scraper.py` | Download single volume | Fine control over one volume |

---

## 🎯 Common Workflows

### First Time Setup
```bash
# 1. Create all folders
python create_volume_folders.py

# 2. Download a volume (edit scrape_volumes.py first)
python scrape_volumes.py
```

### Download Specific Volumes
```bash
# Edit scrape_volumes.py:
# VOLUMES_TO_SCRAPE = [10, 11, 12, 13, 14]
python scrape_volumes.py
```

### Test Before Full Download
```bash
# Edit scrape_volumes.py:
# VOLUMES_TO_SCRAPE = [3]
# MAX_ACTS = 5  # Test with only 5 acts
python scrape_volumes.py

# After verifying:
# MAX_ACTS = None  # Download all acts
python scrape_volumes.py
```

### Check What's Available
Open `volume_reference.txt` to see all 56 volumes with URLs and folder names.

---

## 📊 Expected Results

### Volume 1 (example):
- **URL**: http://bdlaws.minlaw.gov.bd/volume-1.html
- **Acts**: ~42 acts
- **Time**: ~3-4 minutes (at 2 seconds per act)
- **Size**: ~100-200 KB per PDF

### All 56 Volumes:
- **Estimated total**: 2,000-3,000 acts
- **Estimated time**: Several hours
- **Run overnight recommended**

---

## ⚡ Tips

1. **Test first**: Always use `MAX_ACTS = 5` for new volumes
2. **Check folders**: Make sure folders exist before scraping
3. **Internet**: Ensure stable connection for large downloads
4. **Errors**: Script continues on errors, failed acts reported at end
5. **Resume**: Can re-run to download missed acts (skips existing files)

---

## 🔍 Troubleshooting

**No acts found?**
- Verify the volume URL is correct
- Check `volume_reference.txt` for correct URLs

**Folders not found?**
- Run `create_volume_folders.py` first
- Check BASE_DIRECTORY path

**Script stops?**
- Check internet connection
- Re-run the script (it skips existing files)

---

## 📝 Reference Files

After running `create_volume_folders.py`, check:

**`volume_reference.txt`** - Contains:
```
Folder: V03_Act No. IV of 1882 to Act No. III of 1898
URL: http://bdlaws.minlaw.gov.bd/volume-3.html
Description: Act No. IV of 1882 to Act No. III of 1898
```

Use this to:
- Find volume URLs
- Check folder names
- Plan your downloads
