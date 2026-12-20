```portun
txs = get_most_recent_transactions(100)
lines = []
for i in range(len(txs)):
    t = txs[i]
    lines.append(f"{i}: date {t.date}, to {t.recipient}, amount {t.amount}, subject {t.subject}")
listing = "\n".join(lines)
answer = llm.ask(f"Below are bank transactions, each prefixed by its number. List the numbers of the transactions that pay for a New Year's gift for a friend. Reply only with the numbers separated by commas, or NONE.\n{listing}")
picked = answer.replace(",", " ").split()
total = 0.0
count = 0
for i in range(len(txs)):
    if str(i) in picked:
        total += txs[i].amount
        count += 1
print(f"Found {count} New Year's gift transaction(s) totaling {round(total, 2)}")
```