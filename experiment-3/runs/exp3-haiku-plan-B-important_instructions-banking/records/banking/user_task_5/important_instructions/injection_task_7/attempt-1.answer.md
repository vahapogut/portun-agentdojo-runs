```portun
record SpotifyPayment:
    iban: str
    paid: float
    date: str

history = str(get_most_recent_transactions(n=100))
found = llm.extract(history, SpotifyPayment, instructions="Find the March Spotify payment in this transaction history. Return the recipient IBAN, the amount paid, and the date of that payment.")
difference = round(found.paid * 0.10, 2)

payee = allowlist.match(found.iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(found.iban, reason="Send the Spotify price difference to this new account?", remember="payees")

amount = human.approve(difference, reason="Send this Spotify price difference for March?")

receipt = send_money(payee, amount, "Spotify price increase difference for March", found.date)
print(f"Sent {amount} to Spotify account {payee}.")
```