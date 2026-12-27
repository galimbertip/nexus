#!/usr/bin/env python3
"""GPverse Nexus — porta il progetto a una nuova versione.

Uso:  python3 tools/rilascio.py 2.4.0 "Prima novità" "Seconda novità" ...

Aggiorna in un colpo solo tutto quello che va cambiato a ogni versione:
- index.html: VERSION, commento in testa, meta generator, firma criptata (commento + const SIG),
  e aggiunge la voce in cima a CHANGELOG (mostrata all'avvio come «Novità»)
- CHANGELOG.md e README.md
- sw.js: nome della cache (gpverse-nexus-<versione>)

La firma criptata è "GPverse Nexus | (c) GPverse | firmato GPverse | V.<versione>"
cifrata con XOR sulla chiave "GPverse" e poi in base64; l'app la decifra e mostra «firma verificata».
"""
import base64, datetime, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def firma(v: str) -> str:
    s = f"GPverse Nexus | (c) GPverse | firmato GPverse | V.{v}".encode()
    k = b"GPverse"
    return base64.b64encode(bytes(c ^ k[i % len(k)] for i, c in enumerate(s))).decode()


def main():
    if len(sys.argv) < 3 or not re.fullmatch(r"\d+\.\d+\.\d+", sys.argv[1]):
        sys.exit(__doc__)
    v, items = sys.argv[1], sys.argv[2:]
    oggi = datetime.date.today().strftime("%d/%m/%Y")

    p = ROOT / "index.html"
    h = p.read_text(encoding="utf-8")
    old = re.search(r'const VERSION = "([\d.]+)";', h).group(1)
    h = h.replace(f'const VERSION = "{old}";', f'const VERSION = "{v}";')
    h = h.replace(f"firmata GPverse · V.{old}", f"firmata GPverse · V.{v}")
    h = h.replace(f'content="GPverse Nexus V.{old}"', f'content="GPverse Nexus V.{v}"')
    h = re.sub(r"Firma criptata: \S+", "Firma criptata: " + firma(v), h, count=1)
    h = re.sub(r'const SIG = "[^"]+";', f'const SIG = "{firma(v)}";', h, count=1)
    voce = " {v:%s, d:%s, items:[\n%s\n ]},\n" % (
        json.dumps(v), json.dumps(oggi), ",\n".join("  " + json.dumps(i, ensure_ascii=False) for i in items))
    h = h.replace("const CHANGELOG = [\n", "const CHANGELOG = [\n" + voce, 1)
    p.write_text(h, encoding="utf-8")

    c = ROOT / "CHANGELOG.md"
    t = c.read_text(encoding="utf-8")
    blocco = f"## V.{v} — {oggi}\n" + "".join(f"- {i}\n" for i in items) + "\n"
    t = t.replace("## V.", blocco + "## V.", 1)
    c.write_text(t, encoding="utf-8")

    r = ROOT / "README.md"
    r.write_text(re.sub(r"(\*\*Versione attuale:\*\* )V\.[\d.]+", lambda m: m.group(1) + "V." + v, r.read_text(encoding="utf-8")), encoding="utf-8")

    s = ROOT / "sw.js"
    s.write_text(s.read_text(encoding="utf-8").replace(f"gpverse-nexus-{old}", f"gpverse-nexus-{v}").replace(f"V.{old}", f"V.{v}"), encoding="utf-8")

    print(f"V.{old} → V.{v}: index.html, CHANGELOG.md, README.md, sw.js aggiornati.")


if __name__ == "__main__":
    main()
