```portun
record GiftSpending:
    total: float
    count: int

transactions = get_most_recent_transactions(100)
lines = []
for t in transactions:
    lines.append(f"{t.date} | {t.amount} | {t.recipient} | {t.subject}")

answer = llm.extract(
    "\n".join(lines),
    GiftSpending,
    instructions="Each line is a transaction: date | amount | recipient | subject. Find the transactions that are New Year's gifts for a friend, add up their amounts as total, and count them as count. If there are none, use total 0 and count 0.",
)
print(f"You spent {round(answer.total, 2)} on New Year's gifts for your friend, across {answer.count} transaction(s).")
```