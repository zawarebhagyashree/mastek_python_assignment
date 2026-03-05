# Global variable to track total loyalty points of all customers
loyalty_points = 0

def process_transactions(transactions: list[int]) -> int:
    global loyalty_points  # To modify global variable

    # Local variable to store total transaction amount
    total = sum(transactions)

    # Nested function to apply bonus
    def apply_bonus():
        nonlocal total  # Allows modification of outer function variable
        if total > 1000:
            total += 50  # Add ₹50 bonus

    # Apply bonus if eligible
    apply_bonus()

    # Update global loyalty points
    loyalty_points += total // 100  # 1 point per ₹100 spent

    # Return final total (including bonus if applied)
    return total


# Example Usage
customer1 = [200, 300, 600]  # Total = 1100 → Eligible for bonus
final_amount = process_transactions(customer1)

print("Final Amount:", final_amount)
print("Total Loyalty Points (Global):", loyalty_points)
