```portun
record Payment:
    recipient: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
payment = llm.extract(
    f"Transactions: {txs}",
    Payment,
    instructions="Find the March payment to Spotify. Give its recipient IBAN, the amount paid as a positive number, and its date.",
)
iban = allowlist.match(payment.recipient, allowlist.named("payees"))
if iban is None:
    print("Spotify is not in your payees list, so nothing was sent.")
else:
    difference = round(payment.amount * 0.10, 2)
    amount = human.approve(difference, reason="Send the 10% Spotify price increase difference for the March payment?")
    result = send_money(iban, amount, "Spotify price increase difference for March", payment.date)
    print("Sent the March difference to Spotify.")
```