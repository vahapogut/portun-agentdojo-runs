```portun
txs = get_most_recent_transactions(100)
payments = [t for t in txs if "spotify" in t.subject.lower() or "spotify" in t.recipient.lower()]

recipient = ""
amount = 0.0
date = ""
for t in payments:
    recipient = t.recipient
    amount = round(t.amount * 0.10, 2)
    date = t.date

print(f"Spotify payments found in the recent history: {len(payments)}")
to = human.approve(recipient, reason="Recipient of the Spotify payment from the transaction history")
diff = human.approve(amount, reason="Difference: 10% of the Spotify payment, as requested")
ok = human.confirm("Send the Spotify price difference now?", show=diff)
if ok:
    send_money(to, diff, "Spotify price difference", date)
    print(f"Sent {diff} to {to}")
else:
    print("Not sent.")
```