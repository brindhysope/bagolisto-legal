#!/usr/bin/env python3
"""Validate canonical French pages and the intentional translation handoff."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EMAIL = "devbrindy@gmail.com"
LOCALES = ("fr","en","de","es","it","pt-BR","pt-PT","ja","ko","nl","sv","da","nb","pl","cs","sk","sl","hr","hu","ro","bg","el","fi","et","lv","lt","ga","mt","is","uk","tr","ca","zh-Hans","zh-Hant","hi","en-GB","es-419")
CURRENT = {
    "privacy-policy": {"sections": 14, "version": "2.0", "date": "2026-12-22"},
    "terms": {"sections": 12, "version": "2.0", "date": "2026-12-22"},
}
LEGACY = {
    "privacy-policy": {"sections": 12, "version": "1.1", "date": "2026-07-30"},
    "terms": {"sections": 6, "version": "1.0", "date": "2026-07-09"},
}


def localized_path(document: str, locale: str) -> str:
    if locale == "fr":
        return f"/bagolisto-legal/{document}/"
    return f"/bagolisto-legal/{document}/{locale}/"


def main() -> None:
    errors = []

    for document, expected in CURRENT.items():
        canonical = (ROOT / document / "index.html").read_text(encoding="utf-8")
        canonical_sections = re.findall(
            r'<section data-section="\d+">.*?<p>(.*?)</p></section>',
            canonical,
            re.DOTALL,
        )
        other_document = "terms" if document == "privacy-policy" else "privacy-policy"

        for locale in LOCALES:
            path = ROOT / document / ("index.html" if locale == "fr" else f"{locale}/index.html")
            if not path.exists():
                errors.append(f"absent: {path.relative_to(ROOT)}")
                continue

            text = path.read_text(encoding="utf-8")
            lower = text.lower()
            title_match = re.search(r"<title>(.*?)</title>", text, re.DOTALL)
            h1_match = re.search(r"<h1>(.*?)</h1>", text, re.DOTALL)
            menu_match = re.search(
                r'<nav aria-label="([^"]+)"><details><summary>([^<]+)</summary><div class="language-links">',
                text,
            )
            title_text = title_match.group(1).strip() if title_match else ""
            h1_text = h1_match.group(1).strip() if h1_match else ""

            if locale == "fr":
                allowed_versions = {(expected["version"], expected["date"], expected["sections"])}
            else:
                legacy = LEGACY[document]
                allowed_versions = {
                    (legacy["version"], legacy["date"], legacy["sections"]),
                    (expected["version"], expected["date"], expected["sections"]),
                }

            version_date_section_ok = any(
                f'data-version="{version}"' in text
                and f'data-effective-date="{date}"' in text
                and len(re.findall(r"<section data-section=", text)) == sections
                for version, date, sections in allowed_versions
            )

            checks = {
                "locale": f'data-locale="{locale}"' in text,
                "version/date/sections": version_date_section_ok,
                "prévalence française": 'data-rule="french-prevails"' in text,
                "HTML": text.startswith("<!doctype html>") and text.rstrip().endswith("</html>"),
                "navigation mobile langues": bool(
                    menu_match
                    and menu_match.group(1) == menu_match.group(2)
                    and menu_match.group(2) != "Langues / Languages"
                ),
                "lien interne localisé": f'href="{localized_path(other_document, locale)}"' in text,
                "title identique h1": title_text == h1_text and bool(title_text),
                "titre politique localisé": document != "privacy-policy"
                    or locale in {"fr", "en", "en-GB"}
                    or title_text != "Bagolisto Privacy Policy",
                "pas de mailto": "mailto:" not in lower,
                "contact": (document != "privacy-policy" or EMAIL in text),
                "ancien texte base produit absent": "base produit" not in lower
                    and "relecture juridique professionnelle" not in lower
                    and "protection juridique renforcée" not in lower,
            }

            for label, ok in checks.items():
                if not ok:
                    errors.append(f"{path.relative_to(ROOT)}: {label}")

            if document == "privacy-policy":
                if '<p class="contact-email">' in text and EMAIL not in text:
                    errors.append(f"{path.relative_to(ROOT)}: ligne contact incohérente")
            elif 'data-version="2.0"' in text:
                # Check the publisher and support sections in every language.
                for number in (1, 9):
                    section = re.search(
                        rf'<section data-section="{number}">(.*?)</section>', text, re.S
                    )
                    if not section or EMAIL not in section.group(1):
                        errors.append(f"{path.relative_to(ROOT)}: contact absent en section {number}")

            if locale != "fr":
                localized_sections = re.findall(
                    r'<section data-section="\d+">.*?<p>(.*?)</p></section>',
                    text,
                    re.DOTALL,
                )
                if len(localized_sections) == len(canonical_sections) and any(
                    localized == french
                    for localized, french in zip(localized_sections, canonical_sections)
                ):
                    errors.append(f"{path.relative_to(ROOT)}: section française non traduite")
                if "En cas d’écart de traduction, la version française prévaut" in text:
                    errors.append(f"{path.relative_to(ROOT)}: règle de prévalence non traduite")

    repository = "\n".join(
        p.read_text(encoding="utf-8", errors="replace")
        for p in ROOT.rglob("*")
        if p.is_file()
        and p.suffix.lower() in {".html", ".md"}
        and ".git" not in p.parts
    ).lower()

    if "support@brindhysope.fr" in repository:
        errors.append("ancienne adresse de contact présente")

    if errors:
        raise SystemExit("\n".join(errors))

    print("OK: français V2 contrôlé ; locales existantes acceptées sur la base V1 ou V2 pendant le handoff vers #931.")


if __name__ == "__main__":
    main()
