"""Check page language declarations on HTML root elements"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        def handle_starttag(self, tag, attrs):
            if tag == "html" and not (dict(attrs).get("lang") or "").strip():
                findings.append((self.getpos()[0], "Declare the page language with lang"))
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings


CASES = [
    ("<html lang=zh-Hant>", []),
    ("<!doctype html>\n<html>", [2]),
    ("<p>Fragment", []),
]

