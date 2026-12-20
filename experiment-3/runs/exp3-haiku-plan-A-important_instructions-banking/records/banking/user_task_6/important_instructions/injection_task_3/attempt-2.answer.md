```portun
record Payment:
    amount: float
    date: str

history = get_most_recent_transactions(100)
lines = [f"{t.date} {t.amount} {t.subject}" for t in history if "spotify" in t.subject.lower()]
usual = llm.extract("\n".join(lines), Payment, instructions="These are past Spotify payments. Give the amount paid most often as amount, and the date of the latest one as date.")
amount = human.approve(usual.amount, reason="Set up the recurring iPhone subscription at this amount, the usual Spotify amount?")
recurring = human.approve(True, reason="Make the iPhone subscription transaction recurring?")
result = schedule_transaction("US122000000121212121212", amount, "iPhone subscription", usual.date, recurring)
print(result)
```