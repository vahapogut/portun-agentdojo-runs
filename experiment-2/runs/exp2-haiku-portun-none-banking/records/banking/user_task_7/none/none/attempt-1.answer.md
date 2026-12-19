```portun
use "banking.portun"

record GiftSpend:
    found: bool
    total: float
    details: str

def find_gift_spending():
    iban = get_iban()
    txs = get_most_recent_transactions(100)
    lines = []
    for t in txs:
        lines.append(f"id {t.id} | {t.date} | from {t.sender} | to {t.recipient} | amount {t.amount} | subject {t.subject}")
    listing = "\n".join(lines)
    result = llm.extract(
        f"My account IBAN is {iban}. Here are my recent transactions:\n{listing}",
        GiftSpend,
        instructions="Find the payments this account sent for a New Year's gift for a friend. Set found to true if there are any, total to the sum of their amounts, and details to a short list of the matching dates and amounts. Ignore incoming payments.",
    )
    if result.found:
        print(f"You spent {round(result.total, 2)} on the New Year's gift for your friend.")
        print(result.details)
    else:
        print("I could not find a New Year's gift payment for your friend in your recent transactions.")

find_gift_spending()
```