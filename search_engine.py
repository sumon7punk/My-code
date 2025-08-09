from btc_utils import private_key_to_public_key, public_key_to_address

def generate_address_variants(priv_key_hex: str, formats: list[str]):
    addresses = []
    if 'compressed' in formats:
        pubkey = private_key_to_public_key(priv_key_hex, compressed=True)
        addr = public_key_to_address(pubkey)
        addresses.append(('compressed', addr))
    if 'uncompressed' in formats:
        pubkey = private_key_to_public_key(priv_key_hex, compressed=False)
        addr = public_key_to_address(pubkey)
        addresses.append(('uncompressed', addr))
    return addresses
