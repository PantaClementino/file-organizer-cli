#!/usr/bin/env python3
"""File Organizer CLI - Organize files by type automatically."""

import os
import sys
import argparse
from pathlib import Path
from typing import Dict, List

FILE_CATEGORIES = {
    'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
    'documents': ['.pdf', '.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'videos': ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv'],
    'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'],
    'archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    'code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.go', '.rs'],
    'data': ['.json', '.csv', '.xml', '.yaml', '.yml', '.sql']
}

def get_category(extension: str) -> str:
    """Get category for a file extension."""
    ext = extension.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return 'other'

def organize_files(directory: str, preview: bool = False) -> Dict[str, List[str]]:
    """Organize files in directory by type."""
    path = Path(directory)
    if not path.exists():
        print(f"Error: Directory '{directory}' does not exist")
        sys.exit(1)
    
    organized = {}
    
    for file in path.iterdir():
        if file.is_file():
            category = get_category(file.suffix)
            if category not in organized:
                organized[category] = []
            organized[category].append(file.name)
    
    if preview:
        print("\n=== PREVIEW MODE ===")
        print("Files would be organized as follows:\n")
        for category, files in sorted(organized.items()):
            print(f"{category.upper()}/")
            for file in files:
                print(f"  └── {file}")
        print(f"\nTotal: {sum(len(files) for files in organized.values())} files in {len(organized)} categories")
    else:
        for category, files in organized.items():
            category_dir = path / category
            category_dir.mkdir(exist_ok=True)
            for file in files:
                src = path / file
                dst = category_dir / file
                src.rename(dst)
                print(f"Moved: {file} -> {category}/")
        print(f"\nOrganized {sum(len(files) for files in organized.values())} files into {len(organized)} categories")
    
    return organized

def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='File Organizer CLI - Organize files by type automatically',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  file-organizer /path/to/downloads
  file-organizer /path/to/downloads --preview
  file-organizer . --preview
  
Categories:
  images, documents, videos, audio, archives, code, data, other
        '''
    )
    parser.add_argument('directory', help='Directory to organize')
    parser.add_argument('--preview', '-p', action='store_true', 
                       help='Preview changes without moving files')
    
    args = parser.parse_args()
    organize_files(args.directory, preview=args.preview)

if __name__ == '__main__':
    main()
