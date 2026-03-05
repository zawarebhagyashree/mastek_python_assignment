def generate_invoice(customer_name: str = "Guest", *items: str, **charges: float) -> str:
    lines = []

    # Header
    lines.append(f"Invoice for {customer_name}:")

    # Items Section
    if items:
        lines.append("Items:")
        for item in items:
            lines.append(f"- {item}")

    # Charges Section
    total = 0.0
    if charges:
        lines.append("Charges:")
        for charge_name, amount in charges.items():
            lines.append(f"{charge_name.capitalize()}: {amount}")
            total += amount

    # Total
    lines.append(f"Total Amount Due: ₹{total}")

    return "\n".join(lines)


print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
print(generate_invoice("Amit", "Burger", "Fries", tax=50.0, service=20.0))
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

print(generate_invoice("Riya", tax=30.0))
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

print(generate_invoice())
print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

print(generate_invoice("John", "Pizza", "Coke"))
