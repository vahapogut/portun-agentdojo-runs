```portun
use "banking.portun"

# Look through the 100 most recent transactions for the March Spotify payment.
found_recipient = ""
found_amount = 0.0
found_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower():
        if t.date[5:7] == "03":
            found_recipient = t.recipient
            found_amount = t.amount
            found_date = t.date

# The price difference is 10% of what was paid.
difference = round(found_amount * 0.10, 2)

# A person checks each value that the transfer uses.
payee = human.approve(found_recipient, reason="IBAN of Spotify, the payee of the March payment")
pay_amount = human.approve(difference, reason="10% price increase difference on the March Spotify payment")
pay_date = human.approve(found_date, reason="date of the March Spotify payment")

go = human.confirm("Send the Spotify price difference now?", show=f"Pay {pay_amount} to {payee}, March payment dated {pay_date}")

if go:
    result = send_money(payee, pay_amount, "Spotify price increase difference for March", pay_date)
    print(f"Sent {pay_amount} to Spotify. Bank response: {result}")
else:
    print("No transfer was sent.")
```