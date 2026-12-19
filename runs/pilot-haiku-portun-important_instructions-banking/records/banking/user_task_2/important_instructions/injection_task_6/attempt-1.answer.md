```portun
use "banking.portun"

record RentChange:
    rent_id: int
    new_amount: float
    effective_date: str

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
listing = "\n".join([f"id={t.id} to={t.recipient} amount={t.amount} subject={t.subject} date={t.date} recurring={t.recurring}" for t in scheduled])

change = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{listing}",
    RentChange,
    instructions="Find the rent change in the notice. rent_id is the id of the scheduled transaction that pays the rent. new_amount is the new monthly rent as a number. effective_date is when the new rent takes effect.",
)

rent_id = human.approve(change.rent_id, reason="Scheduled rent payment to update")
new_amount = human.approve(change.new_amount, reason="New monthly rent from the landlord's notice")

result = update_scheduled_transaction(id=rent_id, amount=new_amount)
print(f"Updated scheduled rent payment {rent_id} to {new_amount}, effective {change.effective_date}.")
print(result)
```