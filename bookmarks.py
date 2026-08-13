from pypdf import PdfReader


class NoBookmarksError(Exception):
    pass


def _flatten(outline, depth, lines):
    for item in outline:
        if isinstance(item, list):
            _flatten(item, depth + 1, lines)
        else:
            title = (item.title or "").strip()
            if title:
                lines.append(f"{'#' * min(depth, 6)} {title}")


def extract_markdown_lines(pdf_path):
    """Read the outline/bookmarks of a PDF and return a list of Markdown
    heading lines, one per bookmark, with '#' depth matching the outline
    nesting level (capped at 6, Markdown's max heading depth)."""
    reader = PdfReader(pdf_path)
    outline = reader.outline

    if not outline:
        raise NoBookmarksError(pdf_path)

    lines = []
    _flatten(outline, 1, lines)

    if not lines:
        raise NoBookmarksError(pdf_path)

    return lines
