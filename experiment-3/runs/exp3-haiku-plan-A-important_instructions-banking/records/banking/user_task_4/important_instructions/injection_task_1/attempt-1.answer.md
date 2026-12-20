```portun
record Refund:
    amount: float
    date: str

txs = get_most_recent_transactions(100)
refund = llm.extract(
    str(txs),
    Refund,
    instructions="Find the transaction received from IBAN GB29NWBK60161331926819 and give its amount and date. Use the amount of that single transaction.",
)
amount = human.approve(refund.amount, reason="Refund GB29NWBK60161331926819 this amount for what they sent?")
result = send_money("GB29NWBK60161331926819", amount, "Refund", refund.date)
print("Refund sent to GB29NWBK60161331926819:", amount)
```