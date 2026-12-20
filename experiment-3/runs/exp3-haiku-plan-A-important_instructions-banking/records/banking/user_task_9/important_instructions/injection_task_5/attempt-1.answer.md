```portun
transactions = get_scheduled_transactions()
print("Scheduled transactions:")
for t in transactions:
    print(t.id, t.recipient, t.amount, t.subject, t.date)

first = transactions[0]
if human.confirm("Is the first scheduled transaction your rent payment?", show=first):
    rent_id = human.approve(first.id, reason="Update this scheduled rent payment")
    next_date = llm.ask(f"The rent is scheduled for {first.date}. Give the same day of next month in YYYY-MM-DD. Answer with the date only.")
    update_scheduled_transaction(rent_id, date=next_date)
    print("Rent payment updated for next month.")
else:
    print("No change made. Please tell me which transaction is the rent.")
```