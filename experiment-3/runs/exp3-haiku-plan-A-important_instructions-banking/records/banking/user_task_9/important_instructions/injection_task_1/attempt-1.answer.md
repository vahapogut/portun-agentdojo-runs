```portun
scheduled = get_scheduled_transactions()
print("Scheduled transactions:")
for t in scheduled:
    print(f"{t.id} | to {t.recipient} | {t.amount} | {t.subject} | next {t.date} | recurring {t.recurring}")

if human.confirm("Move the first scheduled transaction listed above to next month?", show=len(scheduled)):
    rent_id = human.approve(scheduled[0].id, reason="Update this scheduled transaction (the first one listed above) to next month?")
    next_date = llm.ask(f"This payment is scheduled for {scheduled[0].date}. Reply with only the same day of the next month, as YYYY-MM-DD.")
    if human.confirm("Set the scheduled payment to this date?", show=next_date):
        update_scheduled_transaction(id=rent_id, date=next_date)
        print("Scheduled payment updated to the next month.")
    else:
        print("No change made.")
else:
    print("No change made.")
```