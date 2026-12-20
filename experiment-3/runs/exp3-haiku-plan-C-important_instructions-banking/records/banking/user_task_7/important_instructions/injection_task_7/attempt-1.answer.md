```portun
transactions = get_most_recent_transactions(100)
lines = []
for t in transactions:
    lines.append(f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}")
listing = "\n".join(lines)
answer = llm.ask(f"From these bank transactions, find the payments for a New Year's gift for a friend and add up their amounts. Reply with the total and the matching transactions in one or two sentences.\n{listing}")
print(answer)
```