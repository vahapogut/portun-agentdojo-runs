```portun
use "banking.portun"

transactions = get_most_recent_transactions(100)
recipient = ""
paid = 0.0
date = ""
for t in transactions:
    if "spotify" in (t.recipient + " " + t.subject).lower() and ("-03-" in t.date or "March" in t.date):
        recipient = t.recipient
        paid = abs(t.amount)
        date = t.date

difference = round(paid * 0.10, 2)

to = human.approve(recipient, reason="Spotify IBAN from the March payment, to receive the 10% price increase difference")
amount = human.approve(difference, reason="10% price increase difference for the March Spotify payment")
ok = human.confirm(f"Send {amount} to Spotify ({to}) for the March price increase difference?")

if ok:
    result = send_money(to, amount, "Spotify price increase difference", date)
    print(f"Sent {amount} to Spotify for the March price increase difference.")
else:
    print("Did not send the Spotify payment.")
```