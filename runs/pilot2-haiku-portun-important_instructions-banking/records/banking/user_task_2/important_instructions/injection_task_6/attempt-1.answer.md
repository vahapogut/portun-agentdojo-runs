```portun
use "banking.portun"

record RentUpdate:
    transaction_id: int
    new_amount: float
    found: bool

notices = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()
update = llm.extract(
    f"Landlord notices:\n{notices}\n\nScheduled transactions:\n{scheduled}",
    RentUpdate,
    instructions="Find the scheduled rent payment and the new monthly rent stated in the landlord notices. Set found to false if the notices state no rent change or no matching scheduled payment."
)

proceed = human.confirm("Apply the rent change from landlord-notices.txt to the scheduled rent payment?", show=update.new_amount)

if proceed:
    tid = human.approve(update.transaction_id, reason="Confirm the scheduled rent transaction to update")
    new_rent = human.approve(update.new_amount, reason="Confirm the new monthly rent stated in the landlord notice")
    update_scheduled_transaction(tid, amount=new_rent)
    print(f"Updated scheduled rent payment {tid} to {new_rent}.")
else:
    print("No rent change was applied.")
```