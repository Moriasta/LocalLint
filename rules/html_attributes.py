"""Locate repeated HTML attributes before browsers discard them"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        def handle_starttag(self, tag, attrs):
            names = [key for key, _ in attrs]
            if len(set(names)) < len(names):
                findings.append((self.getpos()[0], f"Duplicate attribute on <{tag}>"))
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings


CASES = [
    ("<span a=b b=c>", []),
    ("<img src=x SRC=y>", [1]),
    ("<div id=x>\n<div id=y>", []),
]

