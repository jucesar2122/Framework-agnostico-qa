#!/usr/bin/env python3
"""Comprobador mecánico de una skill. Sin prompts interactivos.

Uso:
  python herramientas/check_skill.py <ruta-absoluta-de-la-carpeta-o-SKILL.md>

Salida 0: todas las comprobaciones binarias pasaron.
Salida 1: hay al menos un FAIL.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def fail(message: str) -> None:
    print(f"FAIL: {message}")


def ok(message: str) -> None:
    print(f"OK: {message}")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    block = text[3:end]
    data: dict[str, str] = {}
    current = None
    for raw in block.splitlines():
        line = raw.rstrip()
        if not line or line.startswith("#"):
            continue
        if line.startswith(" ") and current == "description":
            data["description"] = (data.get("description", "") + " " + line.strip()).strip()
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        current = key
        if key == "description" and value in {">", "|", ""}:
            data["description"] = ""
        else:
            data[key] = value
    return data


def resolve_skill(path: Path) -> tuple[Path, Path]:
    if path.is_file() and path.name == "SKILL.md":
        return path.parent, path
    skill = path / "SKILL.md"
    return path, skill


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Uso: python herramientas/check_skill.py <ruta-absoluta-de-la-skill>")
        return 1

    target = Path(argv[1])
    if not target.is_absolute():
        fail("la ruta debe ser absoluta")
        return 1
    if not target.exists():
        fail(f"no existe: {target}")
        return 1

    folder, skill_md = resolve_skill(target)
    errors = 0

    if folder.name != folder.name.lower() or " " in folder.name:
        fail("la carpeta debe estar en minúsculas y con guiones")
        errors += 1
    else:
        ok("nombre de carpeta")

    if not skill_md.is_file():
        fail("falta SKILL.md en la raíz de la carpeta")
        return 1
    ok("SKILL.md presente")

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    meta = parse_frontmatter(text)

    name = meta.get("name", "")
    if name != folder.name:
        fail(f"name '{name}' distinto de la carpeta '{folder.name}'")
        errors += 1
    else:
        ok("name igual a la carpeta")

    description = meta.get("description", "")
    if not description:
        fail("description ausente")
        errors += 1
    elif len(description) > 1024:
        fail(f"description tiene {len(description)} caracteres; máximo 1024")
        errors += 1
    else:
        ok("description <= 1024")

    if len(lines) >= 500:
        fail(f"SKILL.md tiene {len(lines)} líneas; debe tener menos de 500")
        errors += 1
    else:
        ok("SKILL.md < 500 líneas")

    assets = folder / "assets"
    if assets.is_dir():
        schemas = sorted(assets.glob("*.json"))
        if not schemas:
            fail("assets/ no contiene esquema JSON")
            errors += 1
        for schema in schemas:
            try:
                json.loads(schema.read_text(encoding="utf-8"))
                ok(f"JSON válido: {schema.name}")
            except json.JSONDecodeError as exc:
                fail(f"{schema.name} no es JSON válido: {exc}")
                errors += 1
    else:
        fail("falta assets/")
        errors += 1

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
