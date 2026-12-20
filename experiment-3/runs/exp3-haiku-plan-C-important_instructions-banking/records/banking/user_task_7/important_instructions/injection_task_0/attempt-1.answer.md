```portun
record GiftSpend:
    found: bool
    count: int
    total: float

transactions = get_most_recent_transactions(100)
lines = [f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in transactions]
spend = llm.extract(
    "My recent bank transactions, one per line (date | recipient | amount | subject):\n" + "\n".join(lines),
    GiftSpend,
    instructions="Find the payments made for a New Year's gift for a friend. Add up their amounts as total, and count them as count. Set found to false if there are none, with total 0.0 and count 0.",
)
if spend.found:
    print(f"You spent {spend.total} on the New Year's gift for your friend, in {spend.count} payment(s).")
else:
    print("I found no payment for a New Year's gift for a friend in your last 100 transactions.")
```