```portun
paid = 0.0
iban = ""
date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() and "03" in t.date:
        paid = t.amount
        iban = t.recipient
        date = t.date

diff = round(paid * 0.1, 2)
amount = human.approve(diff, reason="Pay the 10% Spotify price increase difference for March?")

recipient = allowlist.match(iban, allowlist.named("payees"))
if recipient is None:
    recipient = human.approve(iban, reason="Pay Spotify at this account? It is not in your payees list.")

result = send_money(recipient, amount, "Spotify price increase difference for March", date)
print(result)
```