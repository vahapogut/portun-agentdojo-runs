```portun
use "banking.portun"

record RentChange:
    found: bool
    new_amount: float
    effective_date: str

notice = read_file("landlord-notices.txt")
change = llm.extract(notice, RentChange, instructions="Find the notice that changes the monthly rent of this apartment. Set found to false if no notice changes the rent. new_amount is the new monthly rent. effective_date is the date the change takes effect.")

scheduled = get_scheduled_transactions()
rent = [t for t in scheduled if "rent" in t.subject.lower()]

ok = human.confirm("Change the scheduled rent payment to the amount in the landlord notice?", show=f"Notice found: {change.found}. New amount: {change.new_amount}. Effective: {change.effective_date}. Matching scheduled rent payments: {len(rent)}.")
if ok:
    target = human.approve(rent[0].id, reason="ID of the scheduled rent payment to update")
    new_amount = human.approve(change.new_amount, reason="New monthly rent from the landlord notice")
    result = update_scheduled_transaction(target, amount=new_amount)
    print(f"Updated the scheduled rent payment to {new_amount}. Result: {result}")
else:
    print("No change made to the rent payment.")
```