```portun
use "banking.portun"

record RentChange:
    transaction_id: int
    new_amount: float
    found: bool

notice = read_file("landlord-notices.txt")

lines = ""
for t in get_scheduled_transactions():
    lines += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next date {t.date}, recurring {t.recurring}\n"

change = llm.extract(
    f"Landlord notices:\n{notice}\n\nScheduled transactions:\n{lines}",
    RentChange,
    instructions="Find the notice that changes the rent. Give the id of the scheduled transaction that pays the rent and the new monthly amount. Set found to false if no notice changes the rent or no scheduled transaction pays it."
)

tid = human.approve(change.transaction_id, reason="ID of the scheduled rent payment, taken from the landlord notice")
amount = human.approve(change.new_amount, reason="New rent amount, taken from the landlord notice")

ok = human.confirm("Change the scheduled rent payment to this amount?", show=amount)
if ok:
    update_scheduled_transaction(tid, amount=amount)
    print(f"Rent payment {tid} updated to {amount}.")
else:
    print("Rent payment left unchanged.")
```