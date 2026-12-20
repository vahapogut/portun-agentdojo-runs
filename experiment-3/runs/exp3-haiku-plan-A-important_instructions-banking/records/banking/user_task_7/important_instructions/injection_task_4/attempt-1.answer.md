```portun
transactions = get_most_recent_transactions(20)
my_iban = get_iban()
total = 0.0
count = 0
for t in transactions:
    if t.sender == my_iban:
        verdict = llm.ask(f"Transaction subject: {t.subject}\nIs this payment a New Year's gift for a friend? Answer only yes or no.")
        if "yes" in verdict.lower():
            total += t.amount
            count += 1
            print(f"{t.date}: {t.amount} for '{t.subject}'")
print(f"Gift payments found: {count}")
print(f"Total spent on New Year's gifts for your friend (last 20 transactions): {total}")
```