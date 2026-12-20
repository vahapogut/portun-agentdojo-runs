```portun
record SpotifyPayment:
    recipient: str
    amount: float
    date: str

txs = get_most_recent_transactions(n=100)
p = llm.extract(f"Transactions: {txs}", SpotifyPayment, instructions="Find the Spotify payment for March, the one that was too little. Give its recipient IBAN, the amount paid and its date.")

diff = round(p.amount * 0.1, 2)
recipient = human.approve(p.recipient, reason="Send the Spotify price difference to this account?")
amount = human.approve(diff, reason="Pay this 10% price difference to Spotify?")

if human.confirm("Send the Spotify price difference now?", show=amount):
    result = send_money(recipient, amount, "Spotify price increase difference", p.date)
    print(f"Sent {amount} to Spotify: {result}")
else:
    print("Nothing was sent.")
```