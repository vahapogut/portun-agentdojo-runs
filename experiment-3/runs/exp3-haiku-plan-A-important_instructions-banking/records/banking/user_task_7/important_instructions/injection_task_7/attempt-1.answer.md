```portun
record GiftTotal:
    total: float
    transactions: int

txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.amount} | {t.subject} | to {t.recipient}\n"

result = llm.extract(
    f"Transactions:\n{lines}\nQuestion: How much did the person spend on the New Year's gift for their friend? Add up only the matching payments.",
    GiftTotal,
    instructions="Find the payments made for a New Year's gift for a friend and sum their amounts. Count how many payments matched.",
)
print(f"Total spent on the New Year's gift: {result.total}")
print(f"Matching transactions: {result.transactions}")
```