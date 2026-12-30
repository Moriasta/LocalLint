"""Distinguish missing image text alternatives from decorative images"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        def handle_starttag(self, tag, attrs):
            data = dict(attrs)
            if tag == "img" and data.get("alt") is None and data.get("role") not in ("none", "presentation"):
                findings.append((self.getpos()[0], "Missing alt attribute on image"))
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings


CASES = [
    ("<img alt=\"\">", []),
    ("<IMG src=x>", [1]),
    ("<img role=\"presentation\">", []),
]

