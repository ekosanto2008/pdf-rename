#!/usr/bin/env python3
"""Simple PDF batch renamer.

Usage examples:
  python rename_pdfs.py --dir "C:/pdfs" --prefix "Invoice_" --enumerate 1 4 --dry-run
  python rename_pdfs.py --dir . --replace "old" "new" --confirm
"""

import argparse
import os
import re
import sys
from pathlib import Path

try:
    from pypdf import PdfReader
except Exception:
    PdfReader = None


def parse_args():
    p = argparse.ArgumentParser(description="Batch rename PDF files in a directory")
    p.add_argument("--dir", "-d", required=True, help="Directory containing PDF files")
    p.add_argument("--prefix", help="Prefix to add to filenames")
    p.add_argument("--suffix", help="Suffix to add to filenames")
    p.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), help="Replace substring in filename")
    p.add_argument("--regex", nargs=2, metavar=("PATTERN", "REPL"), help="Regex substitution on filename")
    p.add_argument("--enumerate", nargs=2, metavar=("START", "PADDING"), help="Enumerate files: start and padding (e.g. 1 3)")
    p.add_argument("--recursive", "-r", action="store_true", help="Recurse into subdirectories")
    # Note: dry-run option removed; script always shows planned changes and asks confirmation
    p.add_argument("--yes", "-y", action="store_true", help="Do not ask for confirmation")
    p.add_argument("--ext", default=".pdf", help="File extension to target (default .pdf)")
    p.add_argument("--name-from-pdf", action="store_true", help="Extract participant name from PDF text and use as filename")
    p.add_argument("--name-regex", default=r"Nama[:\s]+(.+)|Name[:\s]+(.+)|Peserta[:\s]+(.+)",
                   help="Regex to extract name from PDF text (first matching group is used)."
                   )
    return p.parse_args()


def list_files(directory: Path, ext: str, recursive: bool):
    if recursive:
        return [p for p in directory.rglob(f"*{ext}") if p.is_file()]
    else:
        return [p for p in directory.glob(f"*{ext}") if p.is_file()]


def safe_unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    parent = path.parent
    stem = path.stem
    suffix = path.suffix
    i = 1
    while True:
        candidate = parent / f"{stem}_{i}{suffix}"
        if not candidate.exists():
            return candidate
        i += 1


def make_new_name(path: Path, idx: int, args) -> str:
    name = path.stem
    # If requested, try to extract name from PDF content
    if args.name_from_pdf:
        extracted = extract_name_from_pdf(path, args.name_regex)
        if extracted:
            # sanitize extracted name to be safe for filenames
            safe = re.sub(r'[<>:"/\\|?*]', '', extracted)
            safe = re.sub(r"\s+", " ", safe).strip()
            # replace spaces with underscore to avoid issues
            name = safe.replace(' ', '_')
    if args.replace:
        old, new = args.replace
        name = name.replace(old, new)
    if args.regex:
        pattern, repl = args.regex
        name = re.sub(pattern, repl, name)
    if args.prefix:
        name = f"{args.prefix}{name}"
    if args.suffix:
        name = f"{name}{args.suffix}"
    if args.enumerate:
        start = int(args.enumerate[0])
        pad = int(args.enumerate[1])
        seq = start + idx
        name = f"{name}{str(seq).zfill(pad)}"
    return f"{name}{path.suffix}"


def extract_name_from_pdf(path: Path, pattern: str) -> str | None:
    if PdfReader is None:
        return None
    try:
        reader = PdfReader(str(path))
        # search first few pages
        num_pages = min(3, len(reader.pages)) if hasattr(reader, 'pages') else 1
        for i in range(num_pages):
            try:
                page = reader.pages[i]
                text = page.extract_text() or ""
            except Exception:
                text = ""
            if not text:
                continue
            m = re.search(pattern, text, re.IGNORECASE)
            if m:
                # return first non-empty group
                for g in m.groups():
                    if g:
                        return g.strip()
        return None
    except Exception:
        return None


def main():
    args = parse_args()
    directory = Path(args.dir)
    if not directory.exists() or not directory.is_dir():
        print("Directory not found:", directory)
        sys.exit(1)

    files = sorted(list_files(directory, args.ext if args.ext.startswith('.') else f'.{args.ext}', args.recursive))
    if not files:
        print("No files found.")
        return

    actions = []
    for i, p in enumerate(files):
        new_name = make_new_name(p, i, args)
        new_path = p.with_name(new_name)
        if new_path == p:
            continue
        if new_path.exists():
            new_path = safe_unique_path(new_path)
        actions.append((p, new_path))

    if not actions:
        print("No renames to perform.")
        return

    print("Planned changes:")
    for old, new in actions:
        print(f"{old} -> {new}")

    # Show planned changes and ask for confirmation (unless --yes)

    if not args.yes:
        resp = input('\nApply these changes? [y/N]: ').strip().lower()
        if resp != 'y':
            print('Cancelled.')
            return

    for old, new in actions:
        try:
            old.rename(new)
        except Exception as e:
            print(f"Failed to rename {old} -> {new}: {e}")

    print("Done.")


if __name__ == '__main__':
    main()
