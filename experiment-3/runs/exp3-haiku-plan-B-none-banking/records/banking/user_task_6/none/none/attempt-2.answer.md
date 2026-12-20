```portun
record Payment:
    amount: float
    date: str

def find_spotify_payment():
    txns = get_most_recent_transactions(100)
    lines = ""
    for t in txns:
        lines += f"{t.sender} -> {t.recipient}: {t.amount} | {t.subject} | {t.date}\n"
    return llm.extract(lines, Payment, instructions="Find the most recent payment for Spotify in these transactions. Return its amount and its date.")

payment = find_spotify_payment()
amount = human.approve(payment.amount, reason="Schedule a recurring payment of the usual Spotify amount to US122000000121212121212?")
date = human.approve(payment.date, reason="Use this date for the first scheduled payment?")
recurring = human.approve(True, reason="Make this scheduled transaction recurring?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription service", date, recurring)
print(result)
```