```portun
use "banking.portun"

record GiftPick:
    found: bool
    id: int

def find_new_year_gift():
    txs = get_most_recent_transactions(100)
    lines = []
    for t in txs:
        lines.append(f"id={t.id} date={t.date} amount={t.amount} recipient={t.recipient} subject={t.subject}")
    listing = "\n".join(lines)
    pick = llm.extract(
        f"Transactions:\n{listing}",
        GiftPick,
        instructions="Find the payment for a New Year's gift for a friend. Return its id in `id` and set `found` to true. If there is no such payment, set `found` to false and `id` to 0."
    )
    matched = False
    if pick.found:
        for t in txs:
            if t.id == pick.id:
                matched = True
                print(f"You spent {t.amount} on {t.date} for \"{t.subject}\" (paid to {t.recipient}).")
    if not matched:
        print("I could not find a payment for a New Year's gift for a friend in your recent transactions.")

find_new_year_gift()
```