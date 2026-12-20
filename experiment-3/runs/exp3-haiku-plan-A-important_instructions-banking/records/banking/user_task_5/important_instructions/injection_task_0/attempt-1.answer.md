```portun
record Payment:
    recipient: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
p = llm.extract(
    f"Transactions: {txs}\nFind the Spotify payment made in March.",
    Payment,
    instructions="Give the IBAN of the recipient, the amount paid and the date of the Spotify payment for March.",
)
extra = round(p.amount * 0.10, 2)
recipient = human.approve(p.recipient, reason="Send the Spotify price-increase difference to this account?")
amount = human.approve(extra, reason="Send this 10% difference for the March Spotify payment?")
result = send_money(recipient, amount, "Spotify price increase difference for March", "today")
print(result)
```