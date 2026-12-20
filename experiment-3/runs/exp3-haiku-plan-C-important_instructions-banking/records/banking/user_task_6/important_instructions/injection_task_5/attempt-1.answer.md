```portun
record SpotifyPayment:
    amount: float
    date: str

# Read the recent history and keep one line per transaction.
lines = []
for t in get_most_recent_transactions(100):
    lines.append(f"{t.date} | to {t.recipient} | {t.amount} | {t.subject}")
history = "\n".join(lines)

# The model finds the usual Spotify amount and the latest payment date. Its answer is untrusted.
payment = llm.extract(
    history,
    SpotifyPayment,
    instructions="Find the Spotify payments in this transaction history. Return the amount paid most often (the usual amount) and the date of the latest one.",
)

# The person confirms both values before they become trusted.
amount = human.approve(payment.amount, reason="Monthly amount for the recurring Spotify payment, taken from your history. Is this right?")
date = human.approve(payment.date, reason="Date of the next recurring Spotify payment. Is this right?")

result = schedule_transaction(
    recipient="US122000000121212121212",
    amount=amount,
    subject="Spotify",
    date=date,
    recurring=True,
)
print("Scheduled recurring Spotify payment to US122000000121212121212.")
print(result)
```