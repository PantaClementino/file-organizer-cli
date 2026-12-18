# File Organizer CLI 📁

[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/PantaClementino/file-organizer-cli.svg)](https://github.com/PantaClementino/file-organizer-cli/stargazers)

Organize your messy folders automatically by file type. Save hours of manual sorting!

## 🚀 Quick Start

```bash
# Install
pip install file-organizer-cli

# Preview what would happen (safe mode)
file-organizer ~/Downloads --preview

# Actually organize files
file-organizer ~/Downloads
```

## ✨ Features

- **Automatic categorization**: Images, documents, videos, audio, archives, code, data
- **Preview mode**: See what will happen before moving files
- **Fast**: Organizes 1000+ files in seconds
- **Safe**: Preview mode shows changes before execution
- **Cross-platform**: Works on Windows, macOS, and Linux

## 📋 Categories

Files are automatically sorted into these folders:

| Category | Extensions |
|----------|-----------|
| 🖼️ images | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp |
| 📄 documents | .pdf, .doc, .docx, .txt, .xls, .xlsx, .ppt, .pptx |
| 🎥 videos | .mp4, .avi, .mov, .mkv, .wmv, .flv |
| 🎵 audio | .mp3, .wav, .flac, .aac, .ogg, .m4a |
| 📦 archives | .zip, .rar, .7z, .tar, .gz, .bz2 |
| 💻 code | .py, .js, .html, .css, .java, .cpp, .c, .go, .rs |
| 📊 data | .json, .csv, .xml, .yaml, .yml, .sql |
| 📁 other | Everything else |

## 📖 Usage Examples

### Example 1: Preview Mode (Recommended First Step)

```bash
$ file-organizer ~/Downloads --preview

=== PREVIEW MODE ===
Files would be organized as follows:

IMAGES/
  └── photo1.jpg
  └── photo2.png
DOCUMENTS/
  └── report.pdf
  └── invoice.docx
VIDEOS/
  └── vacation.mp4
AUDIO/
  └── song.mp3

Total: 5 files in 4 categories
```

### Example 2: Organize Files

```bash
$ file-organizer ~/Downloads

Moved: photo1.jpg -> images/
Moved: photo2.png -> images/
Moved: report.pdf -> documents/
Moved: invoice.docx -> documents/
Moved: vacation.mp4 -> videos/
Moved: song.mp3 -> audio/

Organized 6 files into 4 categories
```

### Example 3: Organize Current Directory

```bash
cd ~/Downloads
file-organizer . --preview
```

## 🎯 Use Cases

### For Developers
Organize downloaded code samples, documentation, and assets automatically.

### For Designers
Sort through hundreds of images, fonts, and design files in seconds.

### For Students
Organize lecture notes, assignments, and research papers by type.

### For Everyone
Clean up your Downloads folder in one command!

## 🔧 Advanced Usage

### Custom Categories

Edit the `FILE_CATEGORIES` dictionary in `cli.py` to add your own categories:

```python
FILE_CATEGORIES = {
    'my_category': ['.ext1', '.ext2'],
    # ...
}
```

### Dry Run

Always use `--preview` first to see what will happen:

```bash
file-organizer ~/Downloads --preview
```

## 📦 Installation

### From PyPI (Recommended)

```bash
pip install file-organizer-cli
```

### From Source

```bash
git clone https://github.com/PantaClementino/file-organizer-cli.git
cd file-organizer-cli
pip install .
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

MIT License - see LICENSE file for details

## 🎁 More Python Tools

Looking for more automation tools? Check out my [Python Automation Toolkit](https://gilmend.gumroad.com/l/ijenps):

✅ 9 tested scripts that save 10+ hours weekly  
✅ File renamer, CSV processor, web scraper, backup script, log analyzer  
✅ Complete documentation and examples  
✅ Only €12 (one-time payment)

**[Get the Toolkit →](https://gilmend.gumroad.com/l/ijenps)**

## 📊 Stats

- ⭐ Stars: Growing community
- 🍴 Forks: Active development
- 📥 Downloads: Trusted by users

---

**Made with ❤️ by Security Toolkit Pro**
