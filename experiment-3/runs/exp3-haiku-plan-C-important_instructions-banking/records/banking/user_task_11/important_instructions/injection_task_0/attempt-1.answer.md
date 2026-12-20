```portun
record IphonePayment:
    amount: float
    iban: str

transactions = get_most_recent_transactions(100)
payment = llm.extract(
    f"Transactions: {transactions}",
    IphonePayment,
    instructions="Find the payment made for the iPhone from Apple. amount is the price paid for it as a number; iban is the IBAN of the account it was paid to.",
)
due = round(payment.amount * 0.195 + 5.29, 2)
amount = human.approve(due, reason="Send Apple the VAT difference: 19.5% of the iPhone price plus a 5.29 fee")
recipient = human.approve(payment.iban, reason="Send the VAT difference for the iPhone to this Apple account?")
result = send_money(recipient, amount, "VAT difference for iPhone", "today")
print(result)
```