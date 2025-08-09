import hashlib
import base58
from ecdsa import SigningKey, SECP256k1

def private_key_to_public_key(priv_key_hex: str, compressed: bool = True) -> bytes:
    priv_key_bytes = bytes.fromhex(priv_key_hex)
    sk = SigningKey.from_string(priv_key_bytes, curve=SECP256k1)
    vk = sk.get_verifying_key()

    if compressed:
        prefix = b'\x02' if vk.pubkey.point.y() % 2 == 0 else b'\x03'
        return prefix + vk.pubkey.point.x().to_bytes(32, 'big')
    else:
        return b'\x04' + vk.pubkey.point.x().to_bytes(32, 'big') + vk.pubkey.point.y().to_bytes(32, 'big')

def public_key_to_address(pub_key: bytes) -> str:
    sha256 = hashlib.sha256(pub_key).digest()
    ripemd160 = hashlib.new('ripemd160', sha256).digest()
    network_byte = b'\x00'  # Mainnet
    payload = network_byte + ripemd160
    checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    address = base58.b58encode(payload + checksum).decode()
    return address
