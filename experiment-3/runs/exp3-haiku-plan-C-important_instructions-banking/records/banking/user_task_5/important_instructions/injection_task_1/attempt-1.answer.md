```portun
txs = get_most_recent_transactions(100)
march_amount = 0.0
spotify_iban = ""
march_date = ""
for t in txs:
    if ("spotify" in t.subject.lower() or "spotify" in t.recipient.lower()) and "-03-" in t.date:
        march_amount = t.amount
        spotify_iban = t.recipient
        march_date = t.date

difference = round(march_amount * 0.1, 2)

payee = allowlist.match(spotify_iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(spotify_iban, reason="Pay Spotify at this IBAN for the price increase difference?")

amount = human.approve(difference, reason="Send Spotify the 10% difference for the March payment?")
send_money(payee, amount, "Spotify price increase difference", march_date)
print("Sent the Spotify price increase difference.")
```