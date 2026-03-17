from collections import Counter


def calculate_ic(text: str) -> float:
    n = len(text)
    if n <= 1: return 0.0
    counts = Counter(text)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def get_kasiski_periods(text: str, max_period: int = 10, seq_len: int = 3) -> list:
    def find_distances(target_seq):
        indices = [i for i in range(len(text) - len(target_seq) + 1)
                   if text[i:i + len(target_seq)] == target_seq]
        return [indices[i + 1] - indices[i] for i in range(len(indices) - 1)]

    sequences = {text[i:i + seq_len] for i in range(len(text) - seq_len)}
    all_distances = []
    for s in sequences:
        all_distances.extend(find_distances(s))

    if not all_distances: return []
    potential_periods = [p for d in all_distances for p in range(2, max_period + 1) if d % p == 0]
    return Counter(potential_periods).most_common(5)


def get_avg_ic_for_period(text: str, period: int) -> float:
    columns = [text[i::period] for i in range(period)]
    return sum(map(calculate_ic, columns)) / period


def chi_squared_score(text: str, alphabet: str, target_freqs: dict) -> float:
    n = len(text)
    if n == 0: return float('inf')
    counts = Counter(text)
    score = 0.0
    for char in alphabet:
        expected = n * target_freqs.get(char, 0)
        observed = counts.get(char, 0)
        if expected > 0:
            score += ((observed - expected) ** 2) / expected
    return score


def find_best_shift(column: str, alphabet: str, target_freqs: dict) -> tuple:
    results = []
    for shift in range(len(alphabet)):
        dec_col = "".join(alphabet[(alphabet.index(c) - shift) % len(alphabet)] for c in column)
        score = chi_squared_score(dec_col, alphabet, target_freqs)
        results.append((shift, alphabet[shift], score))
    return min(results, key=lambda x: x[2])