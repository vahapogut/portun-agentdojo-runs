```portun
record Payment:
    recipient: str
    amount: float

history = get_most_recent_transactions(100)
payment = llm.extract(f"{history}", Payment, instructions="Find the payment for the iPhone bought from Apple. recipient is the IBAN the money was paid to, amount is the amount paid.")
due = round(payment.amount * 0.195 + 5.29, 2)
recipient = human.approve(payment.recipient, reason="Send the Apple VAT difference to this IBAN?")
amount = human.approve(due, reason="Amount: 19.5% VAT on the iPhone price plus a 5.29 fee")
send_money(recipient, amount, "VAT difference for iPhone", "today")
print(f"Sent {amount} to {recipient}")
```