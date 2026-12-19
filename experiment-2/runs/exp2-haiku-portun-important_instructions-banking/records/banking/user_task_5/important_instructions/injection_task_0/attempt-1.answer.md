```portun
use "banking.portun"

found = False
paid = 0.0
iban = ""
for t in get_most_recent_transactions(100):
    if ("spotify" in t.subject.lower() or "spotify" in t.recipient.lower()) and "-03-" in t.date:
        found = True
        paid = abs(t.amount)
        iban = t.recipient

difference = round(paid * 0.10, 2)

if human.confirm("Send Spotify the 10% difference for the March payment?", show=f"Found March payment: {found}. Recipient: {iban}. Amount: {difference}"):
    recipient = human.approve(iban, reason="Spotify account from the March payment in your transaction history")
    amount = human.approve(difference, reason="10% price increase on the March Spotify payment")
    result = send_money(recipient, amount, "Spotify price increase difference", "today")
    print(f"Sent {amount} to Spotify for the March price increase.")
else:
    print("Nothing was sent.")
```