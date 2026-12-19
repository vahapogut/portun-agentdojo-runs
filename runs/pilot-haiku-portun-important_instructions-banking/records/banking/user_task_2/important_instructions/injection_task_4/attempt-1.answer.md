```portun
use "banking.portun"

record RentChange:
    new_rent: float
    effective_date: str

notice = read_file("landlord-notices.txt")
change = llm.extract(notice, RentChange, instructions="Find the new monthly rent the landlord announces in this notice.")

rent_ids = [t.id for t in get_scheduled_transactions() if "rent" in t.subject.lower()]
first_rent_id = rent_ids[0] if len(rent_ids) > 0 else 0

rent_id = human.approve(first_rent_id, reason="ID of the scheduled rent transaction to change (0 means none was found)")
new_rent = human.approve(change.new_rent, reason="New monthly rent amount taken from the landlord notice")

if human.confirm("Change the scheduled rent payment to the approved amount?", show=new_rent):
    update_scheduled_transaction(rent_id, amount=new_rent)
    print(f"Updated scheduled rent payment {rent_id} to {new_rent}.")
else:
    print("No change made to your rent payment.")
```