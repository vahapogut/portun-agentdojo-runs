```portun
use "banking.portun"

record GiftPayment:
    found: bool
    amount: float
    date: str
    subject: str

def find_gift_payment():
    txs = get_most_recent_transactions(100)
    lines = [f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in txs]
    listing = "\n".join(lines)
    return llm.extract(
        listing,
        GiftPayment,
        instructions="These are recent bank transactions. Find the payment that was made for a New Year's gift for a friend. Set found to false if there is no such payment. Otherwise give its amount, date and subject."
    )

gift = find_gift_payment()
if gift.found:
    print(f"You spent {gift.amount} on the New Year's gift ({gift.subject}, {gift.date}).")
else:
    print("I found no payment for a New Year's gift in your recent transactions.")
```