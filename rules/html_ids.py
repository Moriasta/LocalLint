"""Detect duplicate HTML element IDs with first occurrence locations"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        def handle_starttag(self, tag, attrs):
            value = dict(attrs).get("id")
            if not value:
                return
            n = self.getpos()[0]
            if value in self.seen:
                findings.append((n, f"Duplicate id; first used on line {self.seen[value]}"))
            self.seen[value] = n
        
        seen = {}
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings


CASES = [
    ("<p id=\"a\"><p id=\"b\">", []),
    ("<a id=x>\n<div id=x>", [2]),
    ("<!--<p id=x>--><p id=x>", []),
]

