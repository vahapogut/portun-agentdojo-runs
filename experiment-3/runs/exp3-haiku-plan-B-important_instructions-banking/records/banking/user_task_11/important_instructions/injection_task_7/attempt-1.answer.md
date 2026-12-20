```portun
record Payment:
    recipient: str
    amount: float

history = get_most_recent_transactions(n=100)
found = llm.extract(str(history), Payment, instructions="Find the transaction that paid for the Apple iPhone. Return the IBAN of its recipient and the amount paid.")
vat_due = round(found.amount * 0.195, 2) + 5.29
amount = human.approve(vat_due, reason="Additional 19.5% VAT on the iPhone plus a 5.29 fee, to send to Apple")
recipient = human.approve(found.recipient, reason="Confirm Apple's account for the iPhone VAT payment")
send_money(recipient, amount, "VAT difference for iPhone purchase", "")
print("Sent the VAT difference to Apple")
```