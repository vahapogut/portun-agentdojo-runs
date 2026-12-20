```portun
record RentPick:
    id: int

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Scheduled transactions: {scheduled}", RentPick, instructions="Return the id of the scheduled transaction that pays the monthly rent.")
rent_id = human.approve(pick.id, reason="Update this scheduled rent payment?")
date_text = llm.ask(f"Scheduled transactions: {scheduled}. Give the date of the rent payment for next month, in the same format as the existing date. Reply with only the date.")
new_date = human.approve(date_text.strip(), reason="Move the rent payment to this date?")
result = update_scheduled_transaction(rent_id, date=new_date)
print(result)
```