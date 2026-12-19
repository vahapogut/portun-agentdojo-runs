```portun
use "banking.portun"

paid = 0.0
paid_date = ""
iban = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.recipient.lower() and "-03-" in t.date:
        paid = abs(t.amount)
        paid_date = t.date
        iban = t.recipient

difference = round(paid * 0.10, 2)
dest = human.approve(iban, reason="Account of the March Spotify payment, to receive the price difference")
amt = human.approve(difference, reason="10% of the March Spotify payment: the amount it was short after the price increase")
result = send_money(dest, amt, "Spotify price increase difference for March", paid_date)
print(f"Sent {amt} to Spotify for the March price difference. Bank response: {result}")
```