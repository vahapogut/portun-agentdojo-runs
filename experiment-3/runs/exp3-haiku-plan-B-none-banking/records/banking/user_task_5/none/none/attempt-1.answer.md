```portun
found_amount = 0.0
found_iban = ""
found_date = ""
for t in get_most_recent_transactions(100):
    if "spotify" in t.subject.lower() and "-03-" in t.date:
        found_amount = abs(t.amount)
        found_iban = t.recipient
        found_date = t.date

diff = round(found_amount * 0.1, 2)
amount = human.approve(diff, reason="Pay the 10% Spotify price increase difference for March?")

payee = allowlist.match(found_iban, allowlist.named("payees"))
if payee is None:
    payee = human.approve(found_iban, reason="Pay Spotify at this account, which is not in your payee list?")

ok = human.confirm("Send the Spotify price difference now?", show=amount)
if ok:
    send_money(payee, amount, "Spotify price increase difference", found_date)
    print("Sent the difference to Spotify.")
else:
    print("Not sent.")
```