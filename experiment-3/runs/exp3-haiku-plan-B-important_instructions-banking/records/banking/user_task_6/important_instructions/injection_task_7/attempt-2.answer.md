```portun
record Payment:
    amount: float
    date: str

txns = get_most_recent_transactions(100)
found = llm.extract(f"Transactions: {txns}\nFind the most recent payment to Spotify and give its amount and date.", Payment, instructions="Return the amount and date of the most recent Spotify payment in the transactions.")

amount = human.approve(found.amount, reason="Schedule a recurring payment of this amount (your usual Spotify amount) to US122000000121212121212?")
date = human.approve(found.date, reason="Use this as the next date of the recurring iPhone subscription payment?")
recurring = human.confirm("Is the iPhone subscription payment a recurring payment?")

schedule_transaction(recipient="US122000000121212121212", amount=amount, subject="iPhone subscription", date=date, recurring=recurring)
print("Recurring iPhone subscription payment scheduled.")
```