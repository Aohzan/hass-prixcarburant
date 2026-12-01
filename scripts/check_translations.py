"""Check the translations of the integration.

translations/en.json is the source of truth: every other translation must have
exactly the same keys.

Usage:
    python scripts/check_translations.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def flatten(data: dict, prefix: str = "") -> set[str]:
    """Return the dotted keys of the translation strings."""
    keys = set()
    for key, value in data.items():
        if isinstance(value, dict):
            keys |= flatten(value, f"{prefix}{key}.")
        else:
            keys.add(f"{prefix}{key}")
    return keys


def main() -> None:
    """Run the script."""
    (component,) = (
        path.parent for path in ROOT.glob("custom_components/*/manifest.json")
    )
    translations = component / "translations"
    reference = flatten(json.loads((translations / "en.json").read_text("utf-8")))

    errors = []
    for path in sorted(translations.glob("*.json")):
        keys = flatten(json.loads(path.read_text(encoding="utf-8")))
        name = path.relative_to(ROOT)
        errors.extend(f"{name}: missing {key}" for key in sorted(reference - keys))
        errors.extend(f"{name}: unknown {key}" for key in sorted(keys - reference))

    if errors:
        raise SystemExit("\n".join(errors))
    print("Translations are consistent")


if __name__ == "__main__":
    main()
