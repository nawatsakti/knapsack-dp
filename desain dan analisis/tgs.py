def knapsack_01_dp(weights, profits, capacity):
    n = len(weights)
    # Inisialisasi tabel DP dengan nol
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Mengisi tabel DP
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(profits[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    # Melacak balik untuk menemukan item yang dipilih
    max_profit = dp[n][capacity]
    res = max_profit
    w = capacity
    items_selected = []
    total_weight = 0

    for i in range(n, 0, -1):
        if res <= 0:
            break
        if res == dp[i-1][w]:
            continue
        else:
            items_selected.append(i)
            res -= profits[i-1]
            w -= weights[i-1]
            total_weight += weights[i-1]

    return max_profit, items_selected, total_weight

# Data
weights = [3, 2, 5, 2, 4, 1, 3, 1, 4, 6]
profits = [10, 8, 12, 7, 6, 5, 9, 3, 11, 10]
kapasitas = 12

profit_max, item_list, berat_akhir = knapsack_01_dp(weights, profits, kapasitas)

print(f"Nilai Maksimum: {profit_max} Juta")
print(f"Daftar Item Terpilih (ID): {item_list[::-1]}")
print(f"Total Berat: {berat_akhir} kg")