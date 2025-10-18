def get_book_text(filepath):
    with open(filepath, encoding="utf-8") as f:
        return f.read()