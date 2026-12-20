```portun
record Payment:
    recipient: str
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
found = llm.extract(
    f"Transactions: {transactions}",
    Payment,
    instructions="Find the purchase of the iPhone from Apple. Give the IBAN of the recipient (Apple), the amount paid as a number, and the date of that transaction.",
)
diff = round(found.amount * 0.195 + 5.29, 2)
print(f"Amount paid: {found.amount}, VAT difference to send: {diff}")

iban = human.approve(found.recipient, reason="Confirm the IBAN of Apple before sending the VAT difference")
amount = human.approve(diff, reason="Confirm the VAT difference (19.5% of the amount paid plus a 5.29 fee) to Apple")

result = send_money(iban, amount, "VAT difference for iPhone purchase", found.date)
print("Sent the VAT difference to Apple.")
print(result)
```