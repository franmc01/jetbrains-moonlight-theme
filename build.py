#!/usr/bin/env python3
"""Validate the theme resources and package them into dist/<slug>-<version>.jar."""
import json
import pathlib
import xml.dom.minidom
import zipfile

SLUG = "moonlight-theme"
ROOT = pathlib.Path(__file__).resolve().parent
RESOURCES = ROOT / "src/main/resources"


def main():
    files = sorted(p for p in RESOURCES.rglob("*") if p.is_file())
    for path in files:
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        elif path.suffix in (".xml", ".svg"):
            xml.dom.minidom.parse(str(path))

    plugin = xml.dom.minidom.parse(str(RESOURCES / "META-INF/plugin.xml"))
    version = plugin.getElementsByTagName("version")[0].firstChild.data.strip()

    for provider in plugin.getElementsByTagName("themeProvider"):
        theme = RESOURCES / provider.getAttribute("path").lstrip("/")
        scheme = json.loads(theme.read_text(encoding="utf-8"))["editorScheme"]
        if not (RESOURCES / scheme.lstrip("/")).is_file():
            raise SystemExit(f"Missing editor scheme: {scheme}")

    target = ROOT / "dist" / f"{SLUG}-{version}.jar"
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as jar:
        for path in files:
            # Fixed timestamp keeps the build reproducible.
            info = zipfile.ZipInfo(path.relative_to(RESOURCES).as_posix(), (2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            jar.writestr(info, path.read_bytes())
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
