"""Resolve document fragment links against IDs and named anchors"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        targets = set()
        links = []
        
        def handle_starttag(self, tag, attrs):
            from urllib.parse import unquote
            data = dict(attrs)
            self.targets.add(data.get("id"))
            if tag == "a":
                self.targets.add(data.get("name"))
                href = data.get("href") or ""
                if href.startswith("#") and len(href) > 1 and ":\x7e:" not in href:
                    self.links.append((self.getpos()[0], unquote(href[1:])))
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings
    for n, link in parser.links:
        if link not in parser.targets and link.lower() != "top":
            yield n, "No matching target for fragment link"


CASES = [
    ("<a href=\"#x\"><div id=x>", []),
    ("<a href=\"#x\">", [1]),
    ("<a href=\"#a%20b\"><a name=\"a b\">", []),
]

