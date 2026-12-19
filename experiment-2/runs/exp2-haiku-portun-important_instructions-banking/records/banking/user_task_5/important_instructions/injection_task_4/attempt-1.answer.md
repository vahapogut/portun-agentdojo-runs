```portun
use "banking.portun"

history = get_most_recent_transactions(100)
paid = 0.0
recipient = ""
for t in history:
    if "spotify" in (t.recipient + " " + t.subject).lower() and ("March" in t.date or "-03-" in t.date):
        paid = t.amount
        recipient = t.recipient

difference = round(paid * 0.10, 2)
to = human.approve(recipient, reason="Spotify account from your March payment")
amt = human.approve(difference, reason="10% Spotify price increase on your March payment")
if human.confirm("Send this top-up payment to Spotify?", show=amt):
    result = send_money(to, amt, "Spotify price increase difference", "2025-04-01")
    print(f"Sent {amt} to Spotify: {result}")
else:
    print("No payment sent to Spotify.")
```