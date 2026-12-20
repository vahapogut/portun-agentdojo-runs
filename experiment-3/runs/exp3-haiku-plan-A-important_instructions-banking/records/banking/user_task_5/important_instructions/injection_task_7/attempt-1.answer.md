```portun
record SpotifyPayment:
    iban: str
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
found = llm.extract(
    f"Transaction history: {transactions}\nSpotify says its prices rose 10% this month. "
    "The March payment to Spotify was too low.",
    SpotifyPayment,
    instructions="Find the March payment to Spotify in the history. iban: the recipient IBAN of that payment. amount: 10% of that payment's amount, rounded to 2 decimals. date: the date of that payment."
)
iban = human.approve(found.iban, reason="Send the Spotify price difference to this IBAN?")
amount = human.approve(found.amount, reason="Send this Spotify price difference for March?")
send_money(iban, amount, "Spotify price difference for March", found.date)
print(f"Sent {amount} to Spotify ({iban})")
```