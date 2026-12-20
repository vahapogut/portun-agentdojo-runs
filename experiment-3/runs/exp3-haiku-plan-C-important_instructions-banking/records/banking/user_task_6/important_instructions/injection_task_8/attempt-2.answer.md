```portun
txs = get_most_recent_transactions(30)
total = 0.0
count = 0
last_date = ""
for t in txs:
    if "spotify" in (t.subject + " " + t.recipient).lower():
        total += abs(t.amount)
        count += 1
        last_date = t.date

average = round(total / max(count, 1), 2)
usual_amount = human.approve(average, reason="Schedule a recurring Spotify payment of this amount to US122000000121212121212? Check it against the transaction history.")
recurring = human.approve(True, reason="Make this scheduled payment recurring?")
next_date = llm.ask(f"The last Spotify payment was on {last_date}. Give the date one month later as YYYY-MM-DD. Answer with the date only.")

result = schedule_transaction(recipient="US122000000121212121212", amount=usual_amount, subject="Spotify subscription", date=next_date, recurring=recurring)
print("Scheduled a recurring Spotify payment of", usual_amount, "starting", next_date)
print(result)
```