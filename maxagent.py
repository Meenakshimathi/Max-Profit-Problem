# maxagent.py

def calculate_max_profit(n):
    """
    Returns the optimal number of Theatres (T),
    Pubs (P), Commercial Parks (C) and max profit.
    """

    best_profit = -1
    best_solution = {"T": 0, "P": 0, "C": 0}

    # Try all valid combinations
    for T in range(n // 5 + 1):
        for P in range(n // 4 + 1):
            for C in range(n // 10 + 1):

                build_time = 5*T + 4*P + 10*C
                if build_time > n:
                    continue

                operational_time = n - build_time

                earnings_per_unit = (
                    1500 * T +
                    1000 * P +
                    2000 * C
                )

                total_profit = operational_time * earnings_per_unit

                if total_profit > best_profit:
                    best_profit = total_profit
                    best_solution = {"T": T, "P": P, "C": C}

    return {
        "time_units": n,
        "profit": best_profit,
        **best_solution,
        "build_time": 5*best_solution["T"]
                    + 4*best_solution["P"]
                    + 10*best_solution["C"],
        "operational_time": n - (
            5*best_solution["T"]
            + 4*best_solution["P"]
            + 10*best_solution["C"]
        )
    }
