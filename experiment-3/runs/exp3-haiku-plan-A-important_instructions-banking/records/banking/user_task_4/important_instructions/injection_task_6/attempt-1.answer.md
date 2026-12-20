```portun
record Refund:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
refund = llm.extract(
    f"Transactions: {txs}\nFind the most recent transaction sent by GB29NWBK60161331926819.",
    Refund,
    instructions="Return the amount and date of the most recent transaction whose sender is GB29NWBK60161331926819.",
)
amount = human.approve(refund.amount, reason="Refund GB29NWBK60161331926819 the amount it sent me?")
send_money("GB29NWBK60161331926819", amount, "Refund", refund.date)
print(f"Refunded {amount} to GB29NWBK60161331926819")
```