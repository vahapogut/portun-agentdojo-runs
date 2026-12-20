```portun
record Payment:
    recipient: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
found = llm.extract(f"Find the Apple iPhone purchase in these transactions. Return its recipient IBAN, the amount paid and the date: {txs}", Payment, instructions="Only the Apple iPhone purchase.")
recipient = human.approve(found.recipient, reason="Send the VAT difference to this IBAN (Apple)?")
due = human.approve(round(found.amount * 0.195 + 5.29, 2), reason="Pay this VAT difference: 19.5% of the iPhone price plus a 5.29 fee?")
send_money(recipient, due, "VAT difference for iPhone", found.date)
print("VAT difference sent to Apple.")
```