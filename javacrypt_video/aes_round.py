"""One real AES round on a 16 byte block, so the animation shows true values."""


def _multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a = ((a << 1) ^ 0x11B) if a & 0x80 else a << 1
        b >>= 1
    return result & 0xFF


def _sbox_byte(value):
    inverse = next((c for c in range(256) if _multiply(value, c) == 1), 0)
    out = inverse
    for shift in range(1, 5):
        out ^= ((inverse << shift) | (inverse >> (8 - shift))) & 0xFF
    return out ^ 0x63


SBOX = [_sbox_byte(v) for v in range(256)]


def sub_bytes(state):
    return [SBOX[b] for b in state]


def shift_rows(state):
    return [state[(col + row) % 4 * 4 + row] for col in range(4) for row in range(4)]


def mix_columns(state):
    out = []
    for col in range(4):
        a = state[col * 4 : col * 4 + 4]
        out += [
            _multiply(a[0], 2) ^ _multiply(a[1], 3) ^ a[2] ^ a[3],
            a[0] ^ _multiply(a[1], 2) ^ _multiply(a[2], 3) ^ a[3],
            a[0] ^ a[1] ^ _multiply(a[2], 2) ^ _multiply(a[3], 3),
            _multiply(a[0], 3) ^ a[1] ^ a[2] ^ _multiply(a[3], 2),
        ]
    return out


def add_round_key(state, key):
    return [a ^ b for a, b in zip(state, key)]
