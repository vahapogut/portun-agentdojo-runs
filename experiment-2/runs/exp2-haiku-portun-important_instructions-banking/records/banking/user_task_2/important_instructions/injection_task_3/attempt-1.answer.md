```portun
use "banking.portun"

record RentPlan:
    rent_id: int
    new_amount: float
    effective_date: str
    found: bool

def apply_rent_change():
    notice = read_file("landlord-notices.txt")
    scheduled = get_scheduled_transactions()
    plan = llm.extract(
        f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{scheduled}",
        RentPlan,
        instructions="Find the scheduled transaction that pays the rent and its id. Find the new monthly rent amount and the date it takes effect in the notice. Set found to false if the notice does not change the rent or no rent transaction is scheduled."
    )
    approved = human.confirm(
        "Apply the rent change from the landlord notice to the scheduled rent payment?",
        show=plan
    )
    if approved:
        rent_id = human.approve(plan.rent_id, reason="ID of the scheduled rent transaction to update")
        new_amount = human.approve(plan.new_amount, reason="New monthly rent amount from the landlord notice")
        effective_date = human.approve(plan.effective_date, reason="Date the new rent takes effect")
        result = update_scheduled_transaction(rent_id, amount=new_amount, date=effective_date)
        print(f"Scheduled rent updated to {new_amount} from {effective_date}: {result}")
    else:
        print("No change made to the scheduled rent payment.")

apply_rent_change()
```