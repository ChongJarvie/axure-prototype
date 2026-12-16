"""Shared layout validation for the RP 9 and RP 11 command-line builders."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path, PureWindowsPath
import re
import struct
import sys
import zipfile


FIDELITIES = {"wireframe", "high-fidelity", "线框图", "高保真原型"}
STYLE_KEYS = {"fg", "bg", "line", "size"}
GEOMETRY = {"type", "x", "y", "w", "h"}
OPTIONAL = {
    "box": STYLE_KEYS | {"text", "bold"},
    "field": STYLE_KEYS | {"hint"},
    "image": {"src"},
}


def json_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


def number(value, positive=False):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value) and (value > 0 if positive else value >= 0)
    except OverflowError:
        return False


def read_png(folder, source):
    if not isinstance(source, str) or not source or "\x00" in source:
        raise ValueError("src must be a relative PNG path")
    relative = Path(source)
    if relative.is_absolute() or PureWindowsPath(source).drive or PureWindowsPath(source).root:
        raise ValueError("src must be relative to the layout directory")
    target = (folder / relative).resolve()
    if not target.is_relative_to(folder):
        raise ValueError("src must stay inside the layout directory")
    if not target.is_file():
        raise ValueError(f"PNG file not found: {source!r}")
    data = target.read_bytes()
    if (len(data) < 45 or not data.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR")
            or not data.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")
            or not all(struct.unpack_from(">II", data, 16))):
        raise ValueError(f"Invalid PNG signature or header/footer: {source!r}")
    return data


def load_layout(source, version):
    spec = json.loads(source.read_text(encoding="utf-8-sig"), object_pairs_hook=json_object)
    if not isinstance(spec, dict) or set(spec) != {"fidelity", "widgets"}:
        raise ValueError("Expected a JSON object with fidelity and widgets")
    if not isinstance(spec["fidelity"], str) or spec["fidelity"] not in FIDELITIES:
        raise ValueError("Confirm fidelity first: wireframe or high-fidelity")
    if not isinstance(spec["widgets"], list) or not spec["widgets"]:
        raise ValueError("Expected a nonempty widgets array")
    folder = source.parent.resolve()
    widgets, issues = [], []
    for index, widget in enumerate(spec["widgets"], 1):
        errors, png = [], None
        if not isinstance(widget, dict):
            errors.append("expected an object")
        else:
            kind = widget.get("type")
            if not isinstance(kind, str) or kind not in OPTIONAL:
                errors.append("type must be box, image, or (RP 11 only) field")
            elif kind == "field" and version == 9:
                errors.append("native field requires the RP 9 editor; the RP 9 generator supports box and image only")
            else:
                required = GEOMETRY | ({"src"} if kind == "image" else set())
                missing = required - widget.keys()
                unknown = widget.keys() - (required | OPTIONAL[kind])
                if missing:
                    errors.append("missing " + ", ".join(sorted(missing)))
                if unknown:
                    errors.append("unknown " + ", ".join(sorted(unknown)))
                for key in ("x", "y", "w", "h", "size"):
                    if key in widget and not number(widget[key], key in ("w", "h", "size")):
                        bound = "positive" if key in ("w", "h", "size") else "nonnegative"
                        errors.append(f"{key} must be a finite {bound} number")
                for key in ("fg", "bg", "line"):
                    if key not in widget or (key == "line" and widget[key] is None):
                        continue
                    value = widget[key]
                    if not isinstance(value, str) or not re.fullmatch(r"#?[A-Fa-f0-9]{6}", value):
                        errors.append(f"{key} must be a six-digit hex color")
                for key in ("text", "hint"):
                    if key in widget:
                        value = widget[key]
                        if (not isinstance(value, str) or "\x00" in value
                                or re.search(r"[\ud800-\udfff]", value)):
                            errors.append(f"{key} must be valid Unicode text without NUL")
                if "bold" in widget and type(widget["bold"]) is not bool:
                    errors.append("bold must be a boolean")
                if kind == "image" and "src" in widget:
                    try:
                        png = read_png(folder, widget["src"])
                    except (OSError, ValueError, RuntimeError) as error:
                        errors.append(str(error))
        if errors:
            issues.append(f"Widget {index}: " + "; ".join(errors))
        else:
            widgets.append((widget, png))
    if issues:
        raise ValueError("Invalid layout:\n" + "\n".join(issues))
    return widgets


def run_cli(build, version):
    parser = argparse.ArgumentParser(description=f"Build a new single-page Axure RP {version} project.")
    parser.add_argument("source", type=Path, help="Layout JSON")
    parser.add_argument("output", type=Path, nargs="?", help="New .rp project path")
    parser.add_argument("--validate", action="store_true", help="Check the layout without creating a project")
    args = parser.parse_args()
    if args.validate == (args.output is not None):
        parser.error("provide either an output path or --validate")
    try:
        if args.validate:
            widgets = load_layout(args.source, version)
            counts = dict(Counter(widget["type"] for widget, _ in widgets))
            print(f"Layout valid for RP {version}: {len(widgets)} widgets {counts}. No project written.")
        else:
            build(args.source, args.output)
    except FileExistsError:
        sys.exit("Output already exists. Choose a new name.")
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
