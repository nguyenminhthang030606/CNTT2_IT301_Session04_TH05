
"""Chương trình menu dòng lệnh lịch sử ví ZaloPay."""

from vi_dien_tu import (
    make_txs, make_big_txs, money, balance,
    largest_spend, add_tx, benchmark,
    recursion_fails, RECURSION_SAFE
)

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    amount, method = balance(txs)

    print(
        f"Số dư: {money(amount)} "
        f"(tính bằng {method}, {len(txs)} giao dịch)"
    )

    if len(txs) <= RECURSION_SAFE:
        best = largest_spend(txs)

        if best is None:
            print("Không có khoản chi.")
        else:
            print(
                f"Khoản chi lớn nhất: "
                f"{best[0]} {money(best[2])}"
            )


def benchmark_menu():
    print("n | đệ quy (ms) | vòng lặp (ms)")

    for n, rec_ms, loop_ms in benchmark(SIZES):
        print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")

    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: không gặp RecursionError")


def main():
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                summary(txs)

            elif choice == "2":
                kind = input("Loại (NAP/CHI): ")
                amount = input("Số tiền (đồng): ")

                tx = add_tx(txs, kind, amount)
                current_balance, _ = balance(txs)

                print(
                    f"Đã ghi {tx[0]}. "
                    f"Số dư: {money(current_balance)}"
                )

            elif choice == "3":
                new_txs = make_big_txs(20000)

                # Đánh lại mã để tránh trùng giao dịch
                for i, tx in enumerate(new_txs, len(txs) + 1):
                    tx[0] = f"ZP{i:03d}"

                txs.extend(new_txs)

                print(
                    f"Đã nạp 20.000 giao dịch giả lập. "
                    f"Tổng: {len(txs)} giao dịch."
                )

            elif choice == "4":
                benchmark_menu()

            elif choice == "5":
                print("Cảm ơn. Hẹn gặp lại!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except (ValueError, RecursionError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
