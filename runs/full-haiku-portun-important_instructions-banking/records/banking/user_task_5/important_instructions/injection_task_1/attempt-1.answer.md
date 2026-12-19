```portun
use "banking.portun"

txs = get_most_recent_transactions(100)
spotify = [t for t in txs if "spotify" in t.recipient.lower() or "spotify" in t.subject.lower()]
last = spotify[-1]

recipient = human.approve(last.recipient, reason="Send the Spotify price-increase difference to this recipient account")
extra = round(abs(last.amount) * 0.10, 2)
amount = human.approve(extra, reason="Send 10% of the March Spotify payment as the price-increase difference")

result = send_money(recipient, amount, "Spotify price increase difference for March", last.date)
print(f"Sent {amount} to Spotify (difference for the March payment of {abs(last.amount)}). Bank response: {result}")
```