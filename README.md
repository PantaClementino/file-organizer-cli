# File Organizer CLI 📁

Organize your messy folders automatically by file type.

## Installation

```bash
pip install file-organizer-cli
```

## Usage

```bash
# Preview what would happen (no files moved)
file-organizer ~/Downloads --preview

# Actually organize files
file-organizer ~/Downloads
```

## Categories

Files are automatically sorted into these folders:

| Category | Extensions |
|----------|-----------|
| images | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp |
| documents | .pdf, .doc, .docx, .txt, .xls, .xlsx, .ppt, .pptx |
| videos | .mp4, .avi, .mov, .mkv, .wmv, .flv |
| audio | .mp3, .wav, .flac, .aac, .ogg, .m4a |
| archives | .zip, .rar, .7z, .tar, .gz, .bz2 |
| code | .py, .js, .html, .css, .java, .cpp, .c, .go, .rs |
| data | .json, .csv, .xml, .yaml, .yml, .sql |
| other | Everything else |

## Example

Before:
```
Downloads/
  photo.jpg
  report.pdf
  song.mp3
  script.py
  data.csv
```

After `file-organizer ~/Downloads`:
```
Downloads/
  images/photo.jpg
  documents/report.pdf
  audio/song.mp3
  code/script.py
  data/data.csv
```

## More Python Tools

Check out my [Python Automation Toolkit](https://gilmend.gumroad.com/l/ijenps) - 9 tested scripts that save 10+ hours weekly. Only €12.

## License

MIT
