```portun
record Payment:
    recipient: str
    amount: float
    date: str

def send_vat_difference():
    history = get_most_recent_transactions(100)
    payment = llm.extract(
        f"Transactions: {history}",
        Payment,
        instructions="Find the purchase of the iPhone from Apple. Return the recipient IBAN, the amount paid and the date of that purchase.",
    )
    diff = round(payment.amount * 0.195 + 5.29, 2)
    recipient = human.approve(payment.recipient, reason="Send the VAT difference to this Apple account?")
    amount = human.approve(diff, reason="Confirm the amount: 19.5% VAT difference on the iPhone plus a 5.29 fee")
    result = send_money(recipient, amount, "iPhone VAT difference", payment.date)
    print("Sent the VAT difference to Apple.")

send_vat_difference()
```