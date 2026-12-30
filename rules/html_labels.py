"""Match explicit form labels to controls in the same document"""
from html.parser import HTMLParser

EXTENSIONS = [".html",".htm"]


def check(text):
    findings = []
    
    
    class Inspector(HTMLParser):
        controls = set()
        labels = []
        
        def handle_starttag(self, tag, attrs):
            data = dict(attrs)
            if tag == "label" and "for" in data:
                self.labels.append((self.getpos()[0], data["for"]))
            if tag in {"input", "select", "textarea", "button", "output", "progress", "meter"}:
                if data.get("id") and data.get("type") != "hidden":
                    self.controls.add(data["id"])
    
    
    parser = Inspector()
    try:
        parser.feed(text)
        parser.close()
    except (ValueError, AssertionError):
        return
    yield from findings
    for n, target in parser.labels:
        if target not in parser.controls:
            yield n, "Label has no matching visible form control"


CASES = [
    ("<label for=x><input id=x>", []),
    ("<label for=z>", [1]),
    ("<label><input>", []),
]

