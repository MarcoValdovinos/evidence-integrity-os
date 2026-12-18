# [51] Firma PQC real de evidence.json con ML-DSA-65
import json, base64
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

# Cargar tu evidencia real
data = Path("evidence.json").read_bytes()

# Generar llave y firmar
priv = MLDSA65PrivateKey.generate()
pub = priv.public_key()
sig = priv.sign(data)

# Verificar en el momento
pub.verify(sig, data)

# Guardar firma y llave publica
Path("evidence.sig").write_bytes(sig)
Path("evidence_pub.txt").write_text(pub.public_bytes_raw().hex())

print("Evidence firmado:", len(data), "bytes")
print("Firma ML-DSA-65:", len(sig), "bytes")
print("Llave publica guardada en evidence_pub.txt")
print("VERIFICADO - PQC REAL")
