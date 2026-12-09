"""Corrige nomes exibidos colados em identificadores (um lado só basta).
Inclui .json (chaves i18n). Uso: python fix_identifiers2.py [raiz]"""
import pathlib, re, sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
skip_dirs = {".git", "node_modules", "dist", "out"}
code_exts = {".ts", ".tsx", ".js", ".mjs", ".cjs", ".json"}

pat = re.compile(r"(?<=[A-Za-z0-9_])Ilustre Manutenção|Ilustre Manutenção(?=[A-Za-z0-9_])")
pat2 = re.compile(r"(?<![\w-])ilustre-manutencao(?=:)")

changed = []
for p in root.rglob("*"):
    if any(part in skip_dirs for part in p.parts):
        continue
    if not p.is_file() or p.suffix.lower() not in code_exts:
        continue
    try:
        s = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, ValueError):
        continue
    o = s
    s = pat.sub("IlustreManutencao", s)
    s = pat2.sub("ilustreManutencao", s)
    if s != o:
        p.write_text(s, encoding="utf-8")
        changed.append(str(p.relative_to(root)))

print(f"arquivos corrigidos: {len(changed)}")
for c in changed:
    print(" -", c)
