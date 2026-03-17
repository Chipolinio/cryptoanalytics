from itertools import cycle

ALPHABET = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
RUSSIAN_FREQUENCIES = {
    'А': 0.0801, 'Б': 0.0159, 'В': 0.0454, 'Г': 0.0170, 'Д': 0.0298, 'Е': 0.0845,
    'Ж': 0.0094, 'З': 0.0165, 'И': 0.0735, 'Й': 0.0121, 'К': 0.0349, 'Л': 0.0440,
    'М': 0.0321, 'Н': 0.0670, 'О': 0.1097, 'П': 0.0281, 'Р': 0.0473, 'С': 0.0547,
    'Т': 0.0626, 'У': 0.0262, 'Ф': 0.0026, 'Х': 0.0097, 'Ц': 0.0048, 'Ч': 0.0144,
    'Ш': 0.0073, 'Щ': 0.0036, 'Ъ': 0.0004, 'Ы': 0.0190, 'Ь': 0.0174, 'Э': 0.0032,
    'Ю': 0.0064, 'Я': 0.0201
}

def clean_text(raw_text: str) -> str:
    # Очистка и замена Ё на Е для статистики
    text = raw_text.upper().replace('Ё', 'Е')
    return "".join(filter(lambda char: char in ALPHABET, text))

def vigenere_decrypt(ciphertext: str, key: str) -> str:
    clean_key = "".join(filter(lambda c: c in ALPHABET, key.upper()))
    if not clean_key or not ciphertext: return ciphertext
    key_cycle = cycle(clean_key)
    res = []
    for char in ciphertext:
        c_idx = ALPHABET.index(char)
        k_char = next(key_cycle)
        k_idx = ALPHABET.index(k_char)
        res.append(ALPHABET[(c_idx - k_idx) % len(ALPHABET)])
    return "".join(res)

def restore_formatting(original_text: str, decrypted_clean: str) -> str:
    result, clean_idx = [], 0
    for char in original_text:
        u_char = char.upper().replace('Ё', 'Е')
        if u_char in ALPHABET:
            if clean_idx < len(decrypted_clean):
                dec = decrypted_clean[clean_idx]
                result.append(dec if char.isupper() else dec.lower())
                clean_idx += 1
        else: result.append(char)
    return "".join(result)