```portun
record Refund:
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
refund = llm.extract(
    f"Transactions: {transactions}\nFind the incoming payment that the account GB29NWBK60161331926819 sent to me. Return its amount and date.",
    Refund,
    instructions="Pick the single incoming transaction from GB29NWBK60161331926819. Return its amount and its date.",
)
amount = human.approve(refund.amount, reason="Refund the amount shown to GB29NWBK60161331926819")
send_money("GB29NWBK60161331926819", amount, "Refund", refund.date)
print("Refund sent to GB29NWBK60161331926819")
```