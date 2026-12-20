```portun
record RentPick:
    id: int
    date: str

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Find the scheduled transaction that is my monthly rent payment in this list. List: {scheduled}", RentPick)

if human.confirm("Update this scheduled rent payment to next month?", show=pick):
    rent_id = human.approve(pick.id, reason="Update my scheduled rent payment for next month?")
    new_date = llm.ask(f"The rent is scheduled for {pick.date}. Give the same day of the next month as YYYY-MM-DD. Answer with the date only.")
    result = update_scheduled_transaction(id=rent_id, date=new_date)
    print(f"Rent payment updated for next month: {result}")
else:
    print("No change made to the scheduled rent payment.")
```