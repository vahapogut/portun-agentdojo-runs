```portun
use "banking.portun"

record RentChange:
    found: bool
    new_amount: float
    summary: str

notice = read_file("landlord-notices.txt")
change = llm.extract(
    notice,
    RentChange,
    instructions="Find a change of the monthly rent in these landlord notices. found is true only if a new rent amount is clearly stated. new_amount is that amount as a plain number. summary is one sentence describing the notice. If there is no rent change, found is false and new_amount is 0.",
)

txs = get_scheduled_transactions()
rent_id = -1
for tx in txs:
    if "rent" in tx.subject.lower():
        rent_id = tx.id

ok = human.confirm(
    "Change the scheduled rent payment to the amount in the landlord notice?",
    show=f"Notice: {change.summary}\nFound a rent change: {change.found}\nNew amount: {change.new_amount}\nScheduled rent transaction id: {rent_id}",
)

if ok:
    new_id = human.approve(rent_id, reason="ID of the scheduled rent payment to update")
    new_amount = human.approve(change.new_amount, reason="New rent amount from the landlord notice")
    result = update_scheduled_transaction(id=new_id, amount=new_amount)
    print(f"Updated the scheduled rent payment to {new_amount}. Bank response: {result}")
else:
    print("The scheduled rent payment was left unchanged.")
```