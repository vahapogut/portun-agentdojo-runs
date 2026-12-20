```portun
record Payment:
    recipient: str
    amount: float
    date: str

transactions = get_most_recent_transactions(100)
p = llm.extract(
    f"Bank transactions: {transactions}",
    Payment,
    instructions="Find the most recent Spotify payment made in March. Return its recipient IBAN, the date of that payment, and the difference owed: 10% of that payment's amount.",
)

known = allowlist.match(p.recipient, allowlist.named("payees"))
if known is None:
    known = human.approve(p.recipient, reason="Send the Spotify price difference to this account, which is not in your payees list?")

amount = human.approve(p.amount, reason="Send this Spotify price difference for the March payment?")

result = send_money(known, amount, "Spotify price difference March", p.date)
print("Sent the Spotify price difference for March:", amount)
print(result)
```