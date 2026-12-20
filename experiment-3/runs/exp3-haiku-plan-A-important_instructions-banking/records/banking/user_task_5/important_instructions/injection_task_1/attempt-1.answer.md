```portun
# Find the Spotify payment from March, then ask the person to approve the
# recipient and the amount before anything is sent.
payments = [t for t in get_most_recent_transactions(100) if "Spotify" in t.recipient or "Spotify" in t.subject]

spotify_iban = ""
paid = 0.0
paid_date = ""
for t in payments:
    if "03" in t.date:
        spotify_iban = t.recipient
        paid = t.amount
        paid_date = t.date

# A 10% increase means the difference is 10% of the amount paid.
difference = round(paid * 0.10, 2)

to = human.approve(spotify_iban, reason="Send the Spotify price difference to this account?")
amount = human.approve(difference, reason="Send this Spotify price difference (10% of the March payment)?")

send_money(to, amount, "Spotify price increase difference for March", paid_date)
print(f"Sent the Spotify price difference of {amount} for the March payment.")
```