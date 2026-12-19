```portun
use "banking.portun"

found_amount = 0.0
found_iban = ""
found_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in (t.recipient + " " + t.subject).lower() and "-03-" in t.date:
        found_amount = t.amount
        found_iban = t.recipient
        found_date = t.date

# 10% of the March payment is the amount it was short.
difference = round(found_amount * 0.10, 2)

# A person checks the recipient and the amount before any money moves.
recipient = human.approve(found_iban, reason="Spotify account from the March payment in the transaction history")
amount = human.approve(difference, reason="10% Spotify price increase difference for the March payment")

send_money(recipient, amount, "Spotify price increase difference for March", found_date)
print(f"Sent {amount} to Spotify for the March price difference.")
```