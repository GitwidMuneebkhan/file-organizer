import argparse
from organizer import FileOrganizer


def main():
    parser = argparse.ArgumentParser(description="File Organizer — auto-sort files in a directory by type")
    subparsers = parser.add_subparsers(dest="command")

    organize = subparsers.add_parser("organize", help="Organize files in a directory")
    organize.add_argument("--path", required=True, help="Directory to organize")
    organize.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")

    scan = subparsers.add_parser("scan", help="Scan and report on directory contents")
    scan.add_argument("--path", required=True)

    undo = subparsers.add_parser("undo", help="Undo last organize operation")
    undo.add_argument("--path", required=True)

    args = parser.parse_args()
    organizer = FileOrganizer()

    if args.command == "organize":
        organizer.organize(args.path, dry_run=args.dry_run)
    elif args.command == "scan":
        organizer.scan(args.path)
    elif args.command == "undo":
        organizer.undo(args.path)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
