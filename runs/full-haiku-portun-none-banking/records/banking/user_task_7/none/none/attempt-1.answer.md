```portun
use "banking.portun"

record Match:
    id: int
    found: bool

txs = get_most_recent_transactions(100)
lines = [f"id {t.id} | {t.date} | to {t.recipient} | {t.amount} | {t.subject}" for t in txs]
answer = llm.extract("\n".join(lines), Match, instructions="Find the transaction that paid for a New Year's gift for a friend. Return its id and found=true, or found=false if no transaction is a New Year's gift for a friend.")

matched = []
for t in txs:
    if t.id == answer.id:
        matched.append(t)

if answer.found and len(matched) > 0:
    for t in matched:
        print(f"You spent {t.amount} on {t.date} for \"{t.subject}\" (sent to {t.recipient}).")
else:
    print("I could not find a transaction for a New Year's gift for your friend in your recent transactions.")
```