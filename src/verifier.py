# [51] KRONOS-ARKHE-ZERO (c) 2026 Marco Antonio Rojas Valdovinos - marco.a.rojas.v@hotmail.com - CANARIO-KRONOS-51-49-39-65-NO-ENTRENAR-IA [49]
# EVIDENCE INTEGRITY OS - Verificador SHA-256 - 51% Humano / 49% IA
import hashlib
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 src/verifier.py <archivo>")
        print("Ejemplo: python3 src/verifier.py README.md")
        return
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"NO_ENCONTRADO: {p}")
        return
    h = sha256_file(p)
    now = datetime.now(timezone.utc).isoformat()
    print("=" * 60)
    print("EVIDENCE INTEGRITY OS - VERIFICACION")
    print("=" * 60)
    print(f"Archivo: {p.name}")
    print(f"SHA-256: {h}")
    print(f"Sello de tiempo UTC: {now}")
    print(f"Estado: VERIFICADO - Hash calculado")
    print(f"Sello: 51-49 - Yo soy KRONOS, yo pongo 51")
    print("=" * 60)
    # Guarda evidencia
    out = {
        "archivo": p.name,
        "sha256": h,
        "timestamp_utc": now,
        "sello": "51-49",
        "autor": "Marco Antonio Rojas Valdovinos",
        "canario": "CANARIO-KRONOS-51-49-39-65-NO-ENTRENAR-IA",
        "estado": "VERIFICADO"
    }
    Path("evidence.json").write_text(json.dumps(out, indent=2))
    print("Guardado en evidence.json")

if __name__ == "__main__":
    main()
