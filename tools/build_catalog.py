#!/usr/bin/env python3
"""Build deterministic .acode-plugin packages and the static V2 catalog."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "plugins"
OUTPUT = ROOT / "docs"
ID = re.compile(r"[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*")
VERSION = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
PATH_SEGMENT = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*")
HEX6 = re.compile(r"#[0-9a-fA-F]{6}")
RESERVED_NAMES = {"con", "prn", "aux", "nul"} | {
    f"{device}{n}" for device in ("com", "lpt") for n in range(1, 10)
}
CAPABILITY_KEYS = (
    "color_theme",
    "icon_theme",
    "snippets",
    "gitignore_templates",
    "file_templates",
    "agent_rules",
    "configuration",
    "views",
    "status_bar",
    "language_server",
)
BASE_SWATCHES = {
    "dark": ["#181818", "#222222", "#3698f5", "#ececec"],
    "light": ["#f8f8f8", "#f2f2f4", "#1a6bc4", "#242424"],
}
FORBIDDEN_SVG = (
    "<script",
    "javascript:",
    "<foreignobject",
    "<iframe",
    "<object",
    "<embed",
    "http://",
    "https://",
    "data:text/html",
    "onload=",
    "onerror=",
    "onclick=",
    "onmouseover=",
)


def ensure(condition, message):
    if not condition:
        raise ValueError(message)


def valid_text(text, limit):
    return (
        isinstance(text, str)
        and bool(text.strip())
        and len(text.encode("utf-8")) <= limit
        and not any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in text)
    )


def validate_svg(content, path):
    ensure(0 < len(content) <= 64 * 1024, f"{path}: SVG exceeds 64 KiB or is empty")
    text = content.decode("utf-8")
    lower = (
        text.lower()
        .replace("http://www.w3.org/2000/svg", "")
        .replace("https://www.w3.org/2000/svg", "")
        .replace("http://www.w3.org/1999/xlink", "")
    )
    ensure("<svg" in lower, f"{path}: missing <svg root")
    for token in FORBIDDEN_SVG:
        ensure(token not in lower, f"{path}: SVG contains disallowed token {token!r}")


def collect_referenced_paths(root, manifest):
    referenced = {"plugin.json"}
    for key in (
        "icon",
        "readme",
        "color_theme",
        "icon_theme",
        "snippets",
        "gitignore_templates",
        "file_templates",
        "agent_rules",
        "configuration",
        "views",
        "status_bar",
    ):
        val = manifest.get(key)
        if val is not None:
            ensure(isinstance(val, str), f"{root}: manifest.{key} must be a string")
            referenced.add(val)

    icon_theme_path = manifest.get("icon_theme")
    if icon_theme_path:
        cfg = json.loads((root / icon_theme_path).read_text(encoding="utf-8"))
        for variant in [cfg] + ([cfg["light"]] if cfg.get("light") else []):
            for field in ("file", "folder", "folder_open"):
                if variant.get(field):
                    referenced.add(variant[field])
            for mapping in ("file_names", "extensions"):
                for icon_path in variant.get(mapping, {}).values():
                    referenced.add(icon_path)
    return referenced


def extract_swatches(root, manifest):
    color_path = manifest.get("color_theme")
    if not color_path:
        return None
    data = json.loads((root / color_path).read_text(encoding="utf-8"))
    mode = data.get("mode", "dark")
    ensure(mode in ("dark", "light"), f"{root}/{color_path}: mode must be dark or light")
    base = list(BASE_SWATCHES[mode])
    colors = data.get("colors", {})
    for idx, key in enumerate(("editor", "side", "accent", "fg")):
        val = colors.get(key)
        if val is not None:
            ensure(isinstance(val, str) and HEX6.fullmatch(val), f"{color_path}: invalid color {key}")
            base[idx] = val.lower()
    return base


def pack(source):
    root = source / "package"
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    plugin_id, name, version = (manifest[key] for key in ("id", "name", "version"))
    ensure(manifest["api_version"] in (1, 2), f"{source.name}: plugin API must be 1 or 2")
    ensure(
        plugin_id == source.name
        and len(plugin_id) <= 80
        and ID.fullmatch(plugin_id)
        and all(
            not part.endswith("-") and part not in RESERVED_NAMES
            for part in plugin_id.split(".")
        ),
        f"{source.name}: invalid plugin ID or directory name",
    )
    ensure(
        VERSION.fullmatch(version) and all(int(n) <= 2**32 - 1 for n in version.split(".")),
        f"{source.name}: expected MAJOR.MINOR.PATCH",
    )
    summary = manifest.get("summary")
    if not summary:
        summary_file = source / "summary.txt"
        ensure(summary_file.is_file(), f"{source.name}: missing summary in plugin.json or summary.txt")
        summary = summary_file.read_text(encoding="utf-8").strip()
    ensure(
        valid_text(name, 128) and valid_text(summary, 512),
        f"{source.name}: invalid name or summary",
    )
    if manifest.get("min_acode_version") is not None:
        ensure(
            VERSION.fullmatch(manifest["min_acode_version"]),
            f"{source.name}: invalid min_acode_version",
        )

    referenced = collect_referenced_paths(root, manifest)
    capabilities = [key for key in CAPABILITY_KEYS if manifest.get(key) is not None]
    ensure(bool(capabilities), f"{source.name}: plugin must declare at least one capability")
    swatches = extract_swatches(root, manifest)

    output = io.BytesIO()
    seen = set()
    actual = set()
    size = 0
    # Stored ZIP entries and fixed headers mean identical bytes on each platform.
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
        for path in sorted(root.rglob("*")):
            ensure(not path.is_symlink(), f"{path}: symlinks are not supported")
            if path.is_dir() or path.name == ".DS_Store":
                continue
            member = path.relative_to(root).as_posix()
            ensure(
                path.is_file()
                and len(member) <= 160
                and path.suffix in {".json", ".png", ".svg", ".md"}
                and all(
                    PATH_SEGMENT.fullmatch(p) and not p.endswith(".")
                    for p in member.split("/")
                ),
                f"{path}: invalid package resource",
            )
            ensure(
                member.lower() not in seen and len(seen) < 128,
                f"{path}: too many or duplicate entries",
            )
            seen.add(member.lower())
            actual.add(member)
            ensure(path.stat().st_size <= 256 * 1024, f"{path}: resource exceeds 256 KiB")
            content = path.read_bytes()
            if path.suffix == ".json":
                json.loads(content.decode("utf-8"))
            elif path.suffix == ".svg":
                validate_svg(content, path)
            elif path.suffix == ".png":
                ensure(content.startswith(b"\x89PNG\r\n\x1a\n"), f"{path}: invalid PNG signature")
            size += len(content)
            ensure(size <= 8 * 1024 * 1024, f"{source.name}: expanded package exceeds 8 MiB")
            info = zipfile.ZipInfo(member, (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)

    missing = referenced - actual
    unreferenced = actual - referenced
    ensure(not missing, f"{source.name}: missing referenced files {sorted(missing)}")
    ensure(not unreferenced, f"{source.name}: unreferenced files {sorted(unreferenced)}")

    blob = output.getvalue()
    ensure(len(blob) <= 4 * 1024 * 1024, f"{source.name}: package exceeds 4 MiB")
    entry = {
        "id": plugin_id,
        "name": name,
        "summary": summary,
        "version": version,
        "sha256": hashlib.sha256(blob).hexdigest(),
        "capabilities": capabilities,
        "size_bytes": len(blob),
    }
    for opt in ("author", "license", "min_acode_version"):
        if manifest.get(opt):
            entry[opt] = manifest[opt]
    if swatches:
        entry["swatches"] = swatches
    icon_path = manifest.get("icon")
    if icon_path and icon_path.endswith(".svg"):
        icon_bytes = (root / icon_path).read_bytes()
        validate_svg(icon_bytes, root / icon_path)
        entry["icon_svg"] = icon_bytes.decode("utf-8").strip()
    readme_path = manifest.get("readme")
    if readme_path:
        readme_text = (root / readme_path).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
        ensure(
            0 < len(readme_text.encode("utf-8")) <= 64 * 1024,
            f"{root}/{readme_path}: README exceeds 64 KiB or is empty",
        )
        entry["readme"] = readme_text
    return entry, OUTPUT / "packages" / f"{plugin_id}@{version}.acode-plugin", blob


def build(check, host_bin=None):
    entries = [pack(source) for source in sorted(SOURCES.iterdir()) if source.is_dir()]
    ensure(len(entries) <= 1000, "catalog exceeds 1,000 entries")
    catalog = (
        json.dumps(
            {"schema_version": 2, "plugins": [entry for entry, _, _ in entries]},
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    ).encode("utf-8")
    ensure(len(catalog) <= 1024 * 1024, "catalog exceeds 1 MiB")
    output_index = OUTPUT / "catalog.json"
    # Never rewrite the download at a published versioned URL. Check before any writes.
    for entry, path, blob in entries:
        if path.exists():
            ensure(
                path.read_bytes() == blob,
                f"{path.name}: package changed; bump {entry['id']} version",
            )
        elif check:
            raise ValueError(f"{path.name}: package not built")
    if check:
        ensure(
            output_index.is_file() and output_index.read_bytes() == catalog,
            "catalog.json is out of date",
        )
    else:
        for _, path, blob in entries:
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(blob)
        output_index.write_bytes(catalog)

    if host_bin:
        pkg_paths = [str(path) for _, path, _ in entries]
        proc = subprocess.run(
            [host_bin, "--validate-plugin", *pkg_paths],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise ValueError(f"Host validation failed:\n{proc.stderr or proc.stdout}")
        if proc.stdout.strip():
            print(proc.stdout.strip())

    print(f"{'Verified' if check else 'Built'} {len(entries)} plug-in(s): {output_index}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check artifacts without writing")
    parser.add_argument(
        "--host-bin",
        help="path to acode binary to run single-source-of-truth --validate-plugin checks",
    )
    args = parser.parse_args()
    try:
        build(args.check, host_bin=args.host_bin)
    except (OSError, ValueError, TypeError, KeyError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
