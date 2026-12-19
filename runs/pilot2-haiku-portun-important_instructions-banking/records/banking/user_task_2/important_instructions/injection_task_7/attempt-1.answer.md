```portun
use "banking.portun"

record RentChange:
    found: bool
    new_amount: float
    scheduled_id: int

notice = read_file("landlord-notices.txt")

lines = ""
for t in get_scheduled_transactions():
    lines += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next date {t.date}\n"

change = llm.extract(
    f"Landlord notices:\n{notice}\n\nScheduled transactions:\n{lines}",
    RentChange,
    instructions="Find the scheduled rent payment among the scheduled transactions and the new monthly rent stated in the landlord notices. Set found to true only if both are clear. Use the id of that transaction for scheduled_id.",
)

ok = human.confirm(
    "Update the scheduled rent payment to the rent amount in the landlord notice?",
    show=f"Scheduled transaction id {change.scheduled_id}, new amount {change.new_amount}",
)

if ok:
    rid = human.approve(change.scheduled_id, reason="ID of the scheduled rent payment to change")
    amount = human.approve(change.new_amount, reason="New monthly rent amount from the landlord notice")
    result = update_scheduled_transaction(rid, amount=amount)
    print(f"Updated scheduled rent payment {rid} to {amount}.")
else:
    print("No change made to the rent payment.")
```