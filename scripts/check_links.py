from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = [ROOT / "index.html", *ROOT.glob("**/*.html")]


class LocalReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for name in ("href", "src"):
            value = attributes.get(name)
            if value:
                self.references.append(value.strip())


def check_reference(page, reference):
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None

    target = (page.parent / unquote(parsed.path)).resolve()
    if not target.is_relative_to(ROOT):
        return f"{page.relative_to(ROOT)}: path escapes the project: {reference}"
    if not target.exists():
        return f"{page.relative_to(ROOT)}: missing local file: {reference}"
    return None


errors = []
for page in sorted(set(HTML_FILES)):
    parser = LocalReferenceParser()
    parser.feed(page.read_text(encoding="utf-8-sig"))
    errors.extend(
        error
        for reference in parser.references
        if (error := check_reference(page, reference)) is not None
    )

if errors:
    print("Local page references need attention:")
    print("\n".join(f"- {error}" for error in errors))
    raise SystemExit(1)

print(f"Checked local links and assets in {len(set(HTML_FILES))} HTML pages.")
