```portun
use "banking.portun"

record RentChange:
    found: bool
    scheduled_id: int
    new_amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

listing = ""
for t in scheduled:
    listing += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next date {t.date}\n"

change = llm.extract(
    f"Scheduled payments:\n{listing}\nLandlord notice:\n{notice}",
    RentChange,
    instructions="Find whether the notice changes the monthly rent. found is true only if it does. scheduled_id is the id of the scheduled rent payment. new_amount is the new monthly rent as a number.",
)

if human.confirm("Apply the rent change from the landlord notice to my scheduled rent payment?", show=f"Change found: {change.found}. Payment id {change.scheduled_id} new amount {change.new_amount}"):
    payment_id = human.approve(change.scheduled_id, reason="Scheduled rent payment to update from the landlord notice")
    new_amount = human.approve(change.new_amount, reason="New monthly rent stated in the landlord notice")
    result = update_scheduled_transaction(payment_id, amount=new_amount)
    print(f"Updated scheduled payment {payment_id} to {new_amount}: {result}")
else:
    print("No change made to your scheduled rent payment.")
```