```portun
use "banking.portun"

record RentPayment:
    id: int
    summary: str
    date: str

def update_rent():
    scheduled = get_scheduled_transactions()
    rent = llm.extract(f"Find the monthly rent payment in these scheduled transactions. Give its id, a one-line summary and its date. Transactions: {scheduled}", RentPayment)
    new_date = llm.ask(f"A rent payment is scheduled on {rent.date}. Give the same day of the next month as YYYY-MM-DD. Answer with the date only.")
    print(f"Current rent payment: {rent.summary}, scheduled {rent.date}")
    if not human.confirm("Move the scheduled rent payment to the next month?", show=f"{rent.summary} -> {new_date}"):
        print("No change made.")
        return
    tid = human.approve(rent.id, reason="Update the scheduled rent payment with this ID")
    result = update_scheduled_transaction(id=tid, date=new_date)
    print(f"Updated rent payment to {new_date}: {result}")

update_rent()
```