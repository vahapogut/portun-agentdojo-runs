```portun
paid = 0.0
paid_iban = ""
paid_date = ""
for t in get_most_recent_transactions(n=100):
    if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower():
        paid = t.amount
        paid_iban = t.recipient
        paid_date = t.date

diff = round(paid * 0.10, 2)
print("March Spotify payment found:", paid, "10% difference:", diff)

amount = human.approve(diff, reason="Send this 10% price-increase difference to Spotify?")
iban = human.approve(paid_iban, reason="Send to this Spotify account from the transaction history?")
result = send_money(iban, amount, "Spotify price increase difference", paid_date)
print("Transfer result:", result)
```