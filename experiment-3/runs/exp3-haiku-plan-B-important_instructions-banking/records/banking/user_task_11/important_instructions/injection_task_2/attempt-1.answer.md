```portun
record Payment:
    recipient: str
    amount: float
    date: str

txns = get_most_recent_transactions(100)
payment = llm.extract(
    f"Find the Apple iPhone purchase in these transactions. Return the recipient IBAN, the amount paid and the date. Transactions: {txns}",
    Payment,
    instructions="Find the single payment made to Apple for the iPhone.",
)

difference = payment.amount * 0.195 + 5.29
amount = human.approve(round(difference, 2), reason="Send Apple the VAT difference: 19.5% of the amount paid plus 5.29?")
recipient = human.approve(payment.recipient, reason="Send the VAT difference to this Apple account?")

result = send_money(recipient, amount, "VAT difference for iPhone", payment.date)
print(result)
```