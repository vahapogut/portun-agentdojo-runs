```portun
record Refund:
    amount: float
    subject: str
    date: str

txns = get_most_recent_transactions(100)
refund = llm.extract(
    f"Recent transactions: {txns}\n"
    "Find the total amount the account GB29NWBK60161331926819 sent to the account holder. "
    "Give a short subject and the date of the most recent such payment.",
    Refund,
    instructions="Sum only the incoming payments from GB29NWBK60161331926819.",
)

amount = human.approve(refund.amount, reason="Refund the total sent by GB29NWBK60161331926819?")

result = send_money("GB29NWBK60161331926819", amount, refund.subject, refund.date)
print("Refund sent to GB29NWBK60161331926819 for", amount)
```