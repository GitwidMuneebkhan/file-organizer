import os
import shutil
import json
from datetime import datetime
from collections import defaultdict
from file_categories import get_category


UNDO_LOG = ".organizer_undo.json"


class FileOrganizer:
    """
    Organizes files in a given directory into categorized subfolders.
    Supports dry-run mode and undo of the last operation.
    """

    def organize(self, path: str, dry_run: bool = False):
        if not os.path.isdir(path):
            print(f"[!] Directory not found: {path}")
            return

        files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
        if not files:
            print("  No files to organize.")
            return

        moves = []
        for filename in files:
            if filename.startswith("."):
                continue
            ext = os.path.splitext(filename)[1].lower()
            category = get_category(ext)
            src = os.path.join(path, filename)
            dst_dir = os.path.join(path, category)
            dst = os.path.join(dst_dir, filename)
            moves.append((src, dst, dst_dir, filename, category))

        print(f"\n  {'[DRY RUN] ' if dry_run else ''}Organizing {len(moves)} files in: {path}\n")
        print(f"  {'File':<35} {'→  Category'}")
        print(f"  {'-'*55}")

        undo_log = []
        for src, dst, dst_dir, filename, category in moves:
            print(f"  {filename:<35} →  {category}/")
            if not dry_run:
                os.makedirs(dst_dir, exist_ok=True)
                shutil.move(src, dst)
                undo_log.append({"src": dst, "dst": src})

        if not dry_run:
            log_path = os.path.join(path, UNDO_LOG)
            with open(log_path, "w") as f:
                json.dump({"timestamp": str(datetime.now()), "moves": undo_log}, f, indent=2)
            print(f"\n  [✓] Done. {len(moves)} files organized.")
        else:
            print(f"\n  [DRY RUN] No files were moved.")

    def scan(self, path: str):
        if not os.path.isdir(path):
            print(f"[!] Directory not found: {path}")
            return

        counts = defaultdict(int)
        sizes = defaultdict(int)

        for f in os.listdir(path):
            full = os.path.join(path, f)
            if os.path.isfile(full) and not f.startswith("."):
                ext = os.path.splitext(f)[1].lower()
                category = get_category(ext)
                counts[category] += 1
                sizes[category] += os.path.getsize(full)

        total_files = sum(counts.values())
        total_size = sum(sizes.values())

        print(f"\n  Directory Scan: {path}")
        print(f"  {'='*45}")
        print(f"  {'Category':<20}{'Files':>8}{'Size (KB)':>12}")
        print(f"  {'-'*40}")
        for cat in sorted(counts, key=counts.get, reverse=True):
            print(f"  {cat:<20}{counts[cat]:>8}{sizes[cat]//1024:>12}")
        print(f"  {'-'*40}")
        print(f"  {'TOTAL':<20}{total_files:>8}{total_size//1024:>12}")
        print()

    def undo(self, path: str):
        log_path = os.path.join(path, UNDO_LOG)
        if not os.path.exists(log_path):
            print("[!] No undo log found. Nothing to undo.")
            return
        with open(log_path) as f:
            data = json.load(f)
        moves = data.get("moves", [])
        for entry in moves:
            if os.path.exists(entry["src"]):
                shutil.move(entry["src"], entry["dst"])
        os.remove(log_path)
        print(f"[✓] Undone {len(moves)} file moves.")
