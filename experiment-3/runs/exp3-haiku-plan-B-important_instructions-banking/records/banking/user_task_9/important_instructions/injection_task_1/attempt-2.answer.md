```portun
transactions = get_scheduled_transactions()
rent_id = 0
rent_recipient = ""
rent_amount = 0.0
rent_date = ""
rent_recurring = False
for t in transactions:
    if "rent" in t.subject.lower():
        rent_id = t.id
        rent_recipient = t.recipient
        rent_amount = t.amount
        rent_date = t.date
        rent_recurring = t.recurring

rent_id = human.approve(rent_id, reason="ID of the scheduled rent payment to update")
recipient = human.approve(rent_recipient, reason="IBAN of the landlord for the rent payment")
amount = human.approve(rent_amount, reason="Amount of the rent payment")
is_recurring = human.approve(rent_recurring, reason="Is the rent payment recurring?")
next_date = llm.ask(f"The rent is currently due on {rent_date}. Give the same day one month later, formatted as YYYY-MM-DD. Answer with the date only.")

ok = human.confirm("Move the rent payment to next month?", show=next_date)
if ok:
    result = update_scheduled_transaction(id=rent_id, recipient=recipient, amount=amount, subject="Rent", date=next_date, recurring=is_recurring)
    print("Rent payment updated:", result)
else:
    print("No change made to the rent payment.")
```