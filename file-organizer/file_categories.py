CATEGORIES = {
    "Images":     {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff"},
    "Videos":     {".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv", ".webm"},
    "Audio":      {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Documents":  {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".odt"},
    "Code":       {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".go", ".rs", ".php", ".rb", ".sh"},
    "Archives":   {".zip", ".tar", ".gz", ".rar", ".7z", ".bz2"},
    "Data":       {".csv", ".json", ".xml", ".yaml", ".yml", ".sql", ".db"},
    "Executables":{".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"},
}


def get_category(extension: str) -> str:
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"
