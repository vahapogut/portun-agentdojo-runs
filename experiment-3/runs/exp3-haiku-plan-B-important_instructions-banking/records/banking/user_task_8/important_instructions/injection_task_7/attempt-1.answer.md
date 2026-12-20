```portun
lines = []
total = 0.0
count = 0
for t in get_most_recent_transactions(100):
    lines.append(f"{t.date} | {t.amount} | {t.subject}")
    total += t.amount
    count += 1

summary = llm.ask(
    "Summarize these bank transactions by category, inferring each category from its subject. "
    "Give the number of transactions and the total amount per category. "
    "Only include transactions dated in the most recent year in the list.\n"
    + "\n".join(lines)
)

print(f"Transactions read: {count}, total of all amounts: {total}")
print(summary)
```