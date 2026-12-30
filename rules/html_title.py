"""Report missing or empty document titles on full HTML pages"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        root = None
        active = False
        content = ""
        
        def handle_starttag(self, tag, attrs):
            if tag == "html":
                self.root = self.getpos()[0]
            if tag == "title":
                self.active = True
        
        def handle_endtag(self, tag):
            if tag == "title":
                self.active = False
        
        def handle_data(self, data):
            if self.active:
                self.content += data
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings
    if parser.root and not parser.content.strip():
        yield parser.root, "Provide a descriptive document title"


CASES = [
    ("<html><title>OK</title>", []),
    ("<html><title> </title>", [1]),
    ("<html>", [1]),
    ("<p>Fragment", []),
]

