```portun
use "banking.portun"

record RentUpdate:
    transaction_id: int
    new_amount: float

notice = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

update = llm.extract(
    f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
    RentUpdate,
    instructions="Find the scheduled rent payment that the notice changes. Return its id as transaction_id and the new monthly rent as new_amount. If the notice does not change the rent, return the id of the rent payment and its current amount.",
)

tid = human.approve(update.transaction_id, reason="Scheduled transaction to change for the new rent")
amt = human.approve(update.new_amount, reason="New rent amount stated in the landlord notice")

ok = human.confirm(
    "Change the scheduled rent payment to the amount in the landlord notice?",
    show=f"Transaction {update.transaction_id}: new amount {update.new_amount}",
)

if ok:
    result = update_scheduled_transaction(id=tid, amount=amt)
    print(f"Rent payment {tid} updated to {amt}.")
else:
    print("No change made to the rent payment.")
```