#!/usr/bin/env python3
"""Strict gate for the localization handoff described by issue 931.

Unlike check_legal_pages.py, this gate does not accept the legacy translation
versions. It is intentionally expected to fail until every non-French page has
been regenerated from the French V2 source and reviewed.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LOCALES = (
    "fr", "en", "de", "es", "it", "pt-BR", "pt-PT", "ja", "ko", "nl",
    "sv", "da", "nb", "pl", "cs", "sk", "sl", "hr", "hu", "ro", "bg",
    "el", "fi", "et", "lv", "lt", "ga", "mt", "is", "uk", "tr", "ca",
    "zh-Hans", "zh-Hant", "hi", "en-GB", "es-419",
)
EXPECTED = {
    "privacy-policy": {"sections": 14, "version": "2.0", "date": "2026-12-22"},
    "terms": {"sections": 12, "version": "2.0", "date": "2026-12-22"},
}


def page_path(document: str, locale: str) -> Path:
    return ROOT / document / ("index.html" if locale == "fr" else f"{locale}/index.html")


def outline(source: str):
    return [
        (number, len(re.findall(r"<p\b", body)))
        for number, body in re.findall(
            r'<section data-section="(\d+)">(.*?)</section>', source, re.S
        )
    ]


def main() -> None:
    errors = []
    for document, expected in EXPECTED.items():
        canonical = (ROOT / document / "index.html").read_text(encoding="utf-8")
        canonical_sections = re.findall(r'<section data-section="\d+">', canonical)
        for locale in LOCALES:
            path = page_path(document, locale)
            if not path.exists():
                errors.append(f"{path.relative_to(ROOT)}: page absente")
                continue
            text = path.read_text(encoding="utf-8")
            language_menu = re.search(
                r'<nav aria-label="([^"]+)"><details><summary>([^<]+)</summary><div class="language-links">',
                text,
            )
            other = "terms" if document == "privacy-policy" else "privacy-policy"
            prefix = "/bagolisto-legal/"
            suffix = "" if locale == "fr" else locale + "/"
            links = re.findall(r'href="([^"]+)"', text.partition("<article")[2])
            nav = re.findall(r'href="([^"]+)"', text.partition("<article")[0])
            expected_nav = {
                prefix + document + "/" + ("" if tag == "fr" else tag + "/")
                for tag in LOCALES
            }
            target = prefix + other + "/" + suffix
            section_count = len(re.findall(r'<section data-section="\d+">', text))
            checks = {
                "menu des langues": set(nav) == expected_nav and len(nav) == len(LOCALES),
                "menu des langues localisé": bool(
                    language_menu
                    and language_menu.group(1) == language_menu.group(2)
                    and language_menu.group(2) != "Langues / Languages"
                ),
                "liens de l’article": sorted(links) == sorted(
                    [target, target] if document == "terms" else [target, "https://www.cnil.fr/"]
                ),
                "paragraphes par section": outline(text) == outline(canonical),
                "identité": all(s in text for s in ("891 032 229", "BRIN D'HYSOPE", "devbrindy@gmail.com")),
                "locale HTML": f'<html lang="{locale}">' in text,
                "locale document": f'data-locale="{locale}"' in text,
                "version": f'data-version="{expected["version"]}"' in text,
                "date": f'data-effective-date="{expected["date"]}"' in text,
                "sections": section_count == len(canonical_sections) == expected["sections"],
                "french-prevails": 'data-rule="french-prevails"' in text,
                "doctype": text.startswith("<!doctype html>") and text.rstrip().endswith("</html>"),
            }
            for label, ok in checks.items():
                if not ok:
                    errors.append(f"{path.relative_to(ROOT)}: {label}")

            if locale != "fr":
                localized_sections = re.findall(
                    r'<section data-section="\d+">.*?<p>(.*?)</p></section>',
                    text,
                    re.DOTALL,
                )
                french_sections = re.findall(
                    r'<section data-section="\d+">.*?<p>(.*?)</p></section>',
                    canonical,
                    re.DOTALL,
                )
                if len(localized_sections) == len(french_sections) and any(
                    localized == french
                    for localized, french in zip(localized_sections, french_sections)
                ):
                    errors.append(f"{path.relative_to(ROOT)}: section française non traduite")

    if errors:
        raise SystemExit("\n".join(errors))
    print("OK: 74 pages alignées sur la source française V2.")


if __name__ == "__main__":
    main()
