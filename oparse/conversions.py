from __future__ import annotations

from typing import Any, Dict, Tuple
from io import StringIO
from xml.dom import minidom
import csv
import json
import re
import xml.etree.ElementTree as ET

from .deps import HAVE_TOML, HAVE_YAML, _toml, _yaml

# ═══════════════════════════════════════════════════════════════
# Conversion engines
# ═══════════════════════════════════════════════════════════════


def json_to_xml(raw: str,
                root_tag: str = "root",
                item_tag: str = "item") -> Tuple[bool, str]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"

    if isinstance(data, dict) and len(data) == 1:
        root_tag = next(iter(data))
        data     = data[root_tag]

    def _safe_tag(t: str) -> str:
        t = re.sub(r'[^A-Za-z0-9_.\-]', '_', str(t))
        if t and t[0].isdigit():
            t = "_" + t
        return t or "_"

    def build(tag: str, val: Any) -> ET.Element:
        elem = ET.Element(_safe_tag(tag))
        if isinstance(val, dict):
            for k, v in val.items():
                elem.append(build(k, v))
        elif isinstance(val, list):
            for item in val:
                elem.append(build(item_tag, item))
        elif val is None:
            elem.set("null", "true")
        elif isinstance(val, bool):
            elem.text = "true" if val else "false"
        else:
            elem.text = str(val)
        return elem

    try:
        root = build(root_tag, data)
        ugly = ET.tostring(root, encoding="unicode")
        dom  = minidom.parseString(ugly)
        lines = [l for l in
                 dom.toprettyxml(indent="  ").splitlines()
                 if l.strip() and
                 not l.strip().startswith("<?xml")]
        return True, "\n".join(lines)
    except Exception as e:
        return False, f"Conversion error: {e}"


def xml_to_json(raw: str,
                indent: int = 2,
                sort_keys: bool = False) -> Tuple[bool, str]:
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return False, f"XML error: {e}"

    def parse(elem: ET.Element) -> Any:
        result: Dict[str, Any] = {}
        if elem.attrib:
            result["@attributes"] = dict(elem.attrib)
        text = (elem.text or "").strip()
        if text:
            result["#text"] = text
        for child in elem:
            val = parse(child)
            tag = child.tag
            if tag in result:
                existing = result[tag]
                if not isinstance(existing, list):
                    result[tag] = [existing]
                result[tag].append(val)
            else:
                result[tag] = val
        if "#text" in result and len(result) == 1:
            return result["#text"]
        return result

    try:
        out = {root.tag: parse(root)}
        return True, json.dumps(out, indent=indent,
                                ensure_ascii=False,
                                sort_keys=sort_keys)
    except Exception as e:
        return False, f"Conversion error: {e}"


def json_to_yaml(raw: str) -> Tuple[bool, str]:
    if not HAVE_YAML:
        return False, ("pyyaml not installed — "
                       "run: pip install pyyaml")
    try:
        data = json.loads(raw)
        return True, _yaml.dump(
            data,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False,
            indent=2)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"
    except Exception as e:
        return False, f"YAML error: {e}"


def yaml_to_json(raw: str,
                 indent: int = 2,
                 sort_keys: bool = False) -> Tuple[bool, str]:
    if not HAVE_YAML:
        return False, ("pyyaml not installed — "
                       "run: pip install pyyaml")
    try:
        data = _yaml.safe_load(raw)
        return True, json.dumps(data, indent=indent,
                                ensure_ascii=False,
                                sort_keys=sort_keys)
    except Exception as e:
        return False, f"YAML/JSON error: {e}"


def json_to_toml(raw: str) -> Tuple[bool, str]:
    if not HAVE_TOML:
        return False, ("toml not installed — "
                       "run: pip install toml")
    try:
        data = json.loads(raw)
        if not isinstance(data, dict):
            return False, "TOML requires a top-level object (dict)"
        return True, _toml.dumps(data)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"
    except Exception as e:
        return False, f"TOML error: {e}"


def toml_to_json(raw: str,
                 indent: int = 2) -> Tuple[bool, str]:
    if not HAVE_TOML:
        return False, ("toml not installed — "
                       "run: pip install toml")
    try:
        data = _toml.loads(raw)
        return True, json.dumps(data, indent=indent,
                                ensure_ascii=False)
    except Exception as e:
        return False, f"TOML error: {e}"


def json_to_csv(raw: str) -> Tuple[bool, str]:
    """Convert a JSON array of flat objects to CSV."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"

    if not isinstance(data, list):
        # Wrap dict in list
        if isinstance(data, dict):
            data = [data]
        else:
            return False, "JSON must be an array or object"
    if not data:
        return True, ""

    # Collect all keys in order
    fieldnames: list = []
    seen = set()
    for item in data:
        if isinstance(item, dict):
            for k in item:
                if k not in seen:
                    seen.add(k)
                    fieldnames.append(k)

    buf = StringIO()
    w   = csv.DictWriter(buf, fieldnames=fieldnames,
                         extrasaction="ignore",
                         lineterminator="\n")
    w.writeheader()
    for item in data:
        if isinstance(item, dict):
            # Flatten nested to string
            flat = {k: json.dumps(v)
                    if isinstance(v, (dict, list))
                    else v
                    for k, v in item.items()}
            w.writerow(flat)
    return True, buf.getvalue()


def csv_to_json(raw: str,
                delimiter: str = ",",
                indent: int = 2) -> Tuple[bool, str]:
    """Convert CSV to JSON array of objects."""
    try:
        reader = csv.DictReader(
            StringIO(raw), delimiter=delimiter)
        rows   = list(reader)
        if not rows:
            return False, "CSV is empty or has no data rows"
        return True, json.dumps(rows, indent=indent,
                                ensure_ascii=False)
    except Exception as e:
        return False, f"CSV error: {e}"
