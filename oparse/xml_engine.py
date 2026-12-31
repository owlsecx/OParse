from __future__ import annotations

from typing import Tuple
from xml.dom import minidom
import xml.etree.ElementTree as ET

# ═══════════════════════════════════════════════════════════════
# XML engine
# ═══════════════════════════════════════════════════════════════


def xml_format(raw: str) -> Tuple[bool, str]:
    try:
        root = ET.fromstring(raw)
        ugly = ET.tostring(root, encoding="unicode")
        dom  = minidom.parseString(ugly)
        pretty = dom.toprettyxml(indent="  ").strip()
        # remove blank declaration if already present
        lines = [l for l in pretty.splitlines()
                 if l.strip() and
                 not l.strip().startswith("<?xml")]
        return True, "\n".join(lines)
    except ET.ParseError as e:
        return False, f"XML error: {e}"

def xml_minify(raw: str) -> Tuple[bool, str]:
    try:
        root = ET.fromstring(raw)
        for elem in root.iter():
            if elem.text and not elem.text.strip():
                elem.text = None
            if elem.tail and not elem.tail.strip():
                elem.tail = None
        return True, ET.tostring(root, encoding="unicode")
    except ET.ParseError as e:
        return False, f"XML error: {e}"

def xml_validate(raw: str) -> Tuple[bool, str]:
    try:
        root   = ET.fromstring(raw)
        elems  = sum(1 for _ in root.iter())
        attrib = sum(len(e.attrib) for e in root.iter())
        return True, (f"Valid XML  root=<{root.tag}>"
                      f"  elements={elems}"
                      f"  attributes={attrib}")
    except ET.ParseError as e:
        return False, f"Invalid XML: {e}"
