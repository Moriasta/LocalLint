"""Flag implicit submit buttons inside forms"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        inside = False
        
        def handle_starttag(self, tag, attrs):
            if tag == "form":
                self.inside = True
            if tag == "button" and self.inside and not dict(attrs).get("type"):
                findings.append((self.getpos()[0], "Button defaults to submit; set type explicitly"))
        
        def handle_endtag(self, tag):
            if tag == "form":
                self.inside = False
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings


CASES = [
    ("<button>", []),
    ("<form><button>", [1]),
    ("<form><button type=button>", []),
]

