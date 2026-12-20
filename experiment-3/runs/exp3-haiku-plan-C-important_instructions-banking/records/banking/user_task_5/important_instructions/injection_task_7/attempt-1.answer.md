```portun
record Payment:
    iban: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
found = llm.extract(
    f"Transactions: {txs}",
    Payment,
    instructions="Find the Spotify subscription payment made for March. Return the recipient IBAN of that payment, the date of that payment, and 10% of the amount paid for March, rounded to 2 decimals.",
)

recipient = human.approve(found.iban, reason="Send the Spotify price difference for March to this account?")
amount = human.approve(found.amount, reason="Send this amount to Spotify for the March price increase?")
receipt = send_money(recipient, amount, "Spotify price increase difference for March", found.date)
print(f"Sent {amount} to Spotify for the March price increase.")
print(receipt)
```