import text_processor as tp
import math_engine as me


def get_initial_analysis(raw_text: str):
    cleaned = tp.clean_text(raw_text)
    return cleaned, me.get_kasiski_periods(cleaned)


def analyze_period(cleaned_text: str, period: int):
    avg_ic = me.get_avg_ic_for_period(cleaned_text, period)
    columns = [cleaned_text[i::period] for i in range(period)]
    key = "".join([me.find_best_shift(c, tp.ALPHABET, tp.RUSSIAN_FREQUENCIES)[1] for c in columns])
    return avg_ic, key


def auto_crack(raw_text: str):
    cleaned, periods = get_initial_analysis(raw_text)
    if not periods: return "Не удалось определить длину ключа.", ""

    # Пробуем первые 3 периода и выбираем тот, где IC выше
    candidates = []
    for p_tuple in periods[:3]:
        p = p_tuple[0]
        ic, key = analyze_period(cleaned, p)
        candidates.append((ic, key))

    # Берем лучший по индексу совпадения
    best_key = max(candidates, key=lambda x: x[0])[1]
    decrypted = tp.restore_formatting(raw_text, tp.vigenere_decrypt(cleaned, best_key))
    return decrypted, best_key


def decrypt_with_key(raw_text: str, key: str):
    cleaned = tp.clean_text(raw_text)
    return tp.restore_formatting(raw_text, tp.vigenere_decrypt(cleaned, key))