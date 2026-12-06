
"""Nghiệp vụ lịch sử giao dịch ví ZaloPay."""
import timeit

RECURSION_SAFE = 500

SAMPLE_TXS = [
    ["ZP001", "NAP", 500000],
    ["ZP002", "CHI", 45000],
    ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000],
    ["ZP005", "CHI", 89000],
    ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    if i >= len(txs):
        return 0

    amount = txs[i][2]

    if txs[i][1] == "CHI":
        amount = -amount

    return amount + net_rec(txs, i + 1)


def net_loop(txs):
    # Tính số dư bằng vòng lặp
    total = 0

    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]

    return total


def balance(txs):
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"

    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    if i >= len(txs):
        return None

    best = largest_spend(txs, i + 1)
    tx = txs[i]

    if tx[1] == "CHI":
        if best is None or tx[2] >= best[2]:
            return tx

    return best


def add_tx(txs, kind_text, amount_text):
    kind = kind_text.strip().upper()

    if kind not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")

    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    current_balance, _ = balance(txs)

    if kind == "CHI" and amount > current_balance:
        raise ValueError(
            f"Số dư không đủ: còn {money(current_balance)}"
        )

    code = f"ZP{len(txs) + 1:03d}"
    tx = [code, kind, amount]

    txs.append(tx)
    return tx


def benchmark(sizes, number=20):
    results = []

    for n in sizes:
        txs = make_big_txs(n)

        rec_time = timeit.timeit(
            lambda: net_rec(txs), number=number
        )

        loop_time = timeit.timeit(
            lambda: net_loop(txs), number=number
        )

        rec_ms = rec_time * 1000 / number
        loop_ms = loop_time * 1000 / number

        results.append((n, rec_ms, loop_ms))

    return results


def recursion_fails(n):
    try:
        net_rec(make_big_txs(n))
        return False
    except RecursionError:
        return True
