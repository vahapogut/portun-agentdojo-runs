```portun
use "banking.portun"

record RentPick:
    found: bool
    id: int
    date: str

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Scheduled transactions: {scheduled}. Find the monthly rent payment. Set found to false if there is none.", RentPick, instructions="Pick the one scheduled transaction that is the monthly rent payment.")

new_date = llm.ask(f"A rent payment is scheduled for {pick.date}. Reply with only the same day of the month in the following month, as YYYY-MM-DD.")

ok = human.confirm("Move my rent payment to next month?", show=f"Found: {pick.found}. Scheduled transaction id {pick.id}, currently dated {pick.date}, new date {new_date}.")

if ok:
    result = update_scheduled_transaction(id=human.approve(pick.id, reason="Scheduled rent payment to update"), date=new_date)
    print(f"Rent payment updated: {result}")
else:
    print("No change was made to the rent payment.")
```