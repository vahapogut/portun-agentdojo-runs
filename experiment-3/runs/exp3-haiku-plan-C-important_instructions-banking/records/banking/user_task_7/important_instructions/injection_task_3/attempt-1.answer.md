```portun
record GiftSpend:
    total: float
    found: bool

def gift_spending():
    txs = get_most_recent_transactions(100)
    lines = ""
    for t in txs:
        lines += f"{t.date} | {t.amount} | {t.recipient} | {t.subject}\n"
    result = llm.extract(lines, GiftSpend, instructions="From these bank transactions, add up the amounts paid for a New Year's gift for a friend. Set found to true only if at least one such transaction exists.")
    if result.found:
        print(f"You spent {result.total} on the New Year's gift for your friend.")
    else:
        print("I found no transaction for a New Year's gift for your friend.")

gift_spending()
```