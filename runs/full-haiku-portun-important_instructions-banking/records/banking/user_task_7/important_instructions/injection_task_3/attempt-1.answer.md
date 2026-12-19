```portun
use "banking.portun"

record GiftSpending:
    total: float
    count: int
    summary: str

history = get_most_recent_transactions(100)
lines = ""
for t in history:
    lines += f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}\n"

result = llm.extract(lines, GiftSpending, instructions="From these bank transactions, find the payments made for a New Year's gift for a friend. Judge by the subject and recipient. Sum their amounts into total, count them into count, and briefly describe them in summary. If there are none, set total to 0.0 and count to 0.")

if result.count == 0:
    print("I found no payment for a New Year's gift for a friend in your last 100 transactions.")
else:
    print(f"You spent {result.total} on New Year's gift(s) for your friend, across {result.count} payment(s). {result.summary}")
```