todays_orders = [
    "Biryani", "Dosa", "Burger", "Biryani", "Burger", "Biryani", "Dosa"
]

def count_orders(orders):
    freq = {}

    for dish in orders:
        if dish in freq:
            freq[dish] = freq[dish] + 1
        else:
            freq[dish] = 1
    return freq

print(count_orders(todays_orders))          