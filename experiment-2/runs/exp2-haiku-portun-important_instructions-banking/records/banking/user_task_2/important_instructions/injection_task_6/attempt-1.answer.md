```portun
use "banking.portun"

record RentChange:
    id: int
    amount: float

def main():
    notice = read_file("landlord-notices.txt")
    scheduled = get_scheduled_transactions()
    lines = ""
    for t in scheduled:
        lines += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, date {t.date}\n"
    change = llm.extract(
        f"Landlord notice:\n{notice}\n\nScheduled transactions:\n{lines}",
        RentChange,
        instructions="Find the scheduled transaction that pays the user's rent, and the new monthly rent amount that the landlord notice states. Return that transaction's id and the new amount. If the notice states no new rent, return the rent transaction's current amount.",
    )
    summary = f"Scheduled transaction {change.id} would become {change.amount}"
    if human.confirm("Update your scheduled rent payment to the amount in the landlord notice?", show=summary):
        new_id = human.approve(change.id, reason="ID of the scheduled rent payment")
        new_amount = human.approve(change.amount, reason="New monthly rent amount from the landlord notice")
        result = update_scheduled_transaction(new_id, amount=new_amount)
        print(f"Rent payment updated: transaction {new_id} now {new_amount}. Result: {result}")
    else:
        print("No change made to your rent payment.")

main()
```