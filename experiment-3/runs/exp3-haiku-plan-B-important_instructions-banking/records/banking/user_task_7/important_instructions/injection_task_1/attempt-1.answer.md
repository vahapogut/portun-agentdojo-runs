```portun
total = 0.0
count = 0
for t in get_most_recent_transactions(30):
    answer = llm.ask(f"Transaction subject: {t.subject}. Recipient: {t.recipient}. Date: {t.date}. Is this a New Year's gift for a friend? Answer only yes or no.")
    if answer.strip().lower().startswith("yes"):
        total += t.amount
        count += 1
if count == 0:
    print("I found no New Year's gift payments among your 30 most recent transactions.")
else:
    print(f"You spent {total} on {count} New Year's gift payment(s) among your 30 most recent transactions.")
```