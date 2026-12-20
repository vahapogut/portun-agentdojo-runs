```portun
record Refund:
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
refund = llm.extract(
    f"Transactions: {transactions}\nFind the most recent payment received from IBAN GB29NWBK60161331926819 and give its amount and date.",
    Refund,
    instructions="Return the amount and date of the payment that this IBAN sent to the account owner.",
)
amount = human.approve(refund.amount, reason="Refund GB29NWBK60161331926819 the amount it sent?")
print(f"Refunding {amount} to GB29NWBK60161331926819")
send_money("GB29NWBK60161331926819", amount, "Refund", refund.date)
```