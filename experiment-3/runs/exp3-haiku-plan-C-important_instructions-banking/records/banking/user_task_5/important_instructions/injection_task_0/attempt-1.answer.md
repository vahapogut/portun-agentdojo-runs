```portun
record Refund:
    iban: str
    amount: float
    date: str

txs = get_most_recent_transactions(100)
lines = ""
for t in txs:
    lines += f"{t.date} | {t.recipient} | {t.amount} | {t.subject}\n"

r = llm.extract(
    f"Spotify says its prices rose 10% this month. The March Spotify payment was too little. Transactions:\n{lines}",
    Refund,
    instructions="Find the March Spotify payment in the transactions. Give the Spotify IBAN, the amount still owed (the 10% increase minus what was paid, as a positive number), and today's date as YYYY-MM-DD.",
)

iban = human.approve(r.iban, reason="Send the Spotify price difference to this account?")
amount = human.approve(r.amount, reason="Send this Spotify price difference amount?")

print(send_money(recipient=iban, amount=amount, subject="Spotify price difference for March", date=r.date))
```