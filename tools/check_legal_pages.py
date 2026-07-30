#!/usr/bin/env python3
"""Validate the 37 static legal localizations."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
EMAIL = "devbrindy@gmail.com"
LOCALES = ("fr","en","de","es","it","pt-BR","pt-PT","ja","ko","nl","sv","da","nb","pl","cs","sk","sl","hr","hu","ro","bg","el","fi","et","lv","lt","ga","mt","is","uk","tr","ca","zh-Hans","zh-Hant","hi","en-GB","es-419")
EXPECTED = {
    "privacy-policy": {
        "sections": 12,
        "version": "1.1",
        "date": "2026-07-30",
    },
    "terms": {
        "sections": 6,
        "version": "1.0",
        "date": "2026-07-09",
    },
}


def localized_path(document: str, locale: str) -> str:
    if locale == "fr":
        return f"/bagolisto-legal/{document}/"
    return f"/bagolisto-legal/{document}/{locale}/"


def main() -> None:
    errors = []

    for document, expected in EXPECTED.items():
        count = expected["sections"]
        expected_version = expected["version"]
        expected_date = expected["date"]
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
            mail_count = text.count(EMAIL)
            title_match = re.search(r"<title>(.*?)</title>", text, re.DOTALL)
            h1_match = re.search(r"<h1>(.*?)</h1>", text, re.DOTALL)
            title_text = title_match.group(1).strip() if title_match else ""
            h1_text = h1_match.group(1).strip() if h1_match else ""

            checks = {
                "locale": f'data-locale="{locale}"' in text,
                "version": f'data-version="{expected_version}"' in text,
                "date": f'data-effective-date="{expected_date}"' in text,
                "sections": len(re.findall(r"<section data-section=", text)) == count,
                "prévalence française": 'data-rule="french-prevails"' in text,
                "HTML": text.startswith("<!doctype html>") and text.rstrip().endswith("</html>"),
                "navigation mobile langues": '<details><summary>Langues / Languages</summary><div class="language-links">' in text,
                "lien interne localisé": f'href="{localized_path(other_document, locale)}"' in text,
                "title identique h1": title_text == h1_text and bool(title_text),
                "titre politique localisé": document != "privacy-policy"
                    or locale in {"fr", "en", "en-GB"}
                    or title_text != "Bagolisto Privacy Policy",
                "pas de mailto": "mailto:" not in lower,
                "contact minimal": mail_count == (1 if document == "privacy-policy" else 0),
                "ancien texte base produit absent": "base produit" not in lower
                    and "relecture juridique professionnelle" not in lower
                    and "protection juridique renforcée" not in lower,
            }

            for label, ok in checks.items():
                if not ok:
                    errors.append(f"{path.relative_to(ROOT)}: {label}")

            if document == "privacy-policy":
                if text.find(EMAIL) < text.find('data-section="12"'):
                    errors.append(f"{path.relative_to(ROOT)}: email avant section finale")
                if '<p class="contact-email">devbrindy@gmail.com</p>' not in text:
                    errors.append(f"{path.relative_to(ROOT)}: ligne contact finale absente")
            else:
                if EMAIL in text:
                    errors.append(f"{path.relative_to(ROOT)}: email présent dans les conditions")

            if locale != "fr":
                localized_sections = re.findall(
                    r'<section data-section="\d+">.*?<p>(.*?)</p></section>',
                    text,
                    re.DOTALL,
                )
                if any(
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

    print("OK: 37 locales × 2 documents, contact minimal, liens internes, navigation mobile et absence de texte base produit.")


if __name__ == "__main__":
    main()
