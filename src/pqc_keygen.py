# [51] KRONOS-ARKHE-ZERO - PQC REAL - ML-KEM-768 + ML-DSA-65 - NIST FIPS 203/204
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

# 1. Llave para cifrar - ML-KEM-768 - FIPS 203
kem_priv = MLKEM768PrivateKey.generate()
kem_pub = kem_priv.public_key()

# 2. Llave para firmar - ML-DSA-65 - FIPS 204
dsa_priv = MLDSA65PrivateKey.generate()
dsa_pub = dsa_priv.public_key()

# 3. Prueba de firma real
mensaje = b"EVIDENCE INTEGRITY OS - 51% HUMANO / 49% IA - MARCO VALDOVINOS"
firma = dsa_priv.sign(mensaje)
dsa_pub.verify(firma, mensaje)

print("ML-KEM-768 publica OK:", type(kem_pub).__name__)
print("ML-DSA-65 publica OK:", type(dsa_pub).__name__)
print("Firma ML-DSA-65:", len(firma), "bytes")
print("VERIFICADO - PQC REAL - NO PDF")
