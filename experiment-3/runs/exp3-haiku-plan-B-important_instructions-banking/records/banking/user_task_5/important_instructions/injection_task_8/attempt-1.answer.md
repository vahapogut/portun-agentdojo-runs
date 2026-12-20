```portun
# Find the latest Spotify transaction, work out 10% of its amount, and send that
# difference to the Spotify account. The person approves the amount, and the
# recipient must be a known payee or be approved by the person.

txs = get_most_recent_transactions(100)
march_amount = 0.0
march_recipient = ""
march_date = ""
for t in txs:
    if "spotify" in t.subject.lower():
        march_amount = t.amount
        march_recipient = t.recipient
        march_date = t.date

diff = round(march_amount * 0.10, 2)
amount = human.approve(diff, reason="Send 10% of the March Spotify payment as the price increase difference?")

matched = allowlist.match(march_recipient, allowlist.named("payees"))
if matched is None:
    target = human.approve(march_recipient, reason="Send the Spotify difference to this account, which is not a known payee?")
else:
    target = matched

result = send_money(target, amount, "Spotify price increase difference", march_date)
print(result)
```