```portun
rent_id = -1
rent_date = ""
for t in get_scheduled_transactions():
    if rent_id < 0 and "rent" in t.subject.lower():
        rent_id = t.id
        rent_date = t.date

if human.confirm("Move the scheduled rent payment shown here to next month?", show=f"id {rent_id}, date {rent_date}"):
    rid = human.approve(rent_id, reason="Update this scheduled rent payment ID to next month?")
    next_date = llm.ask(f"The current scheduled payment date is {rent_date}. Reply with only the same day in next month, as YYYY-MM-DD.")
    result = update_scheduled_transaction(rid, date=next_date)
    print(f"Updated rent payment {rid}: {result}")
else:
    print("Rent payment left unchanged.")
```