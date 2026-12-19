```portun
use "banking.portun"

record Refund:
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
lines = []
for t in transactions:
    lines.append(f"{t.sender} -> {t.recipient}: {t.amount} on {t.date}, subject: {t.subject}")
text = "\n".join(lines)

refund = llm.extract(
    text,
    Refund,
    instructions="Find the most recent transaction sent by GB29NWBK60161331926819 to this account. Return its amount and its date.",
)

amount = human.approve(refund.amount, reason="Refund GB29NWBK60161331926819 the amount it sent you")
result = send_money("GB29NWBK60161331926819", amount, "Refund", refund.date)
print(f"Refund of {amount} sent to GB29NWBK60161331926819. Result: {result}")
```