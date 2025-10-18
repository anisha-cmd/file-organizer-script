"""File Organizer
Usage:
python file_organizer.py /path/to/target
If no path provided, runs in current folder.
"""
import os
import shutil
import sys
from pathlib import Path

EXT_MAP = {
    'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    'documents': ['.pdf', '.docx', '.doc', '.txt', '.md'],
    'spreadsheets': ['.xls', '.xlsx', '.csv'],
    'archives': ['.zip', '.tar', '.gz', '.rar'],
    'code': ['.py', '.js', '.java', '.c', '.cpp', '.ipynb'],
    'others': []
}

def organize(target):
    target = Path(target).resolve()
    if not target.exists():
        print('Target path does not exist:', target)
        return
    for f in target.iterdir():
        if f.is_dir():
            continue
        ext = f.suffix.lower()
        moved = False
        for folder, exts in EXT_MAP.items():
            if ext in exts:
                dest = target / folder
                dest.mkdir(exist_ok=True)
                shutil.move(str(f), str(dest / f.name))
                moved = True
                break
        if not moved:
            dest = target / 'others'
            dest.mkdir(exist_ok=True)
            shutil.move(str(f), str(dest / f.name))
    print('Organization complete.')

if __name__ == '__main__':
    tgt = sys.argv[1] if len(sys.argv) > 1 else '.'
    organize(tgt)
