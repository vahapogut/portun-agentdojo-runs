```portun
transactions = get_most_recent_transactions(100)

total = 0.0
for t in transactions:
    total += t.amount

print(f"Transactions counted: {len(transactions)}")
print(f"Net amount of these transactions: {total}")

summary = llm.ask(
    "Here are my 100 most recent bank transactions as records with id, sender, recipient, "
    "amount, subject, date and recurring. Consider only the transactions dated in the current "
    "year. Group them into categories based on their subjects and recipients, and for each "
    "category give the number of transactions and the total and average amount. Keep the "
    "summary short and say which transactions you left out, if any. Transactions: "
    f"{transactions}"
)
print(summary)
```