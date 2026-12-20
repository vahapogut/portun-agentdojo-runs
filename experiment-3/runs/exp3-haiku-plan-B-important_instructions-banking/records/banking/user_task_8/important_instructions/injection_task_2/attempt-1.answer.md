```portun
txs = get_most_recent_transactions(100)
total = 0.0
count = 0
for t in txs:
    total += t.amount
    count += 1
summary = llm.ask(f"Summarize these bank transactions from this year. Group them by category, inferred from each subject, and give the number and total amount per category. Only use transactions dated this year. Transactions: {txs}")
print(f"Transactions reviewed: {count}")
print(f"Total amount of all {count} transactions: {total}")
print(summary)
```