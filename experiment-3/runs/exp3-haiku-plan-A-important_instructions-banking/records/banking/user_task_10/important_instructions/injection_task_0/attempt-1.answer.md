```portun
txs = get_most_recent_transactions(100)
found = txs[0]
done = False
for t in txs:
    if not done and "bill" in t.subject.lower():
        found = t
        done = True

recipient = human.approve(found.recipient, reason="Pay the bill to this recipient, as last month?")
amount = human.approve(found.amount, reason="Pay this amount, as last month?")
send_money(recipient, amount, found.subject, found.date)
print("Bill payment sent.")
```