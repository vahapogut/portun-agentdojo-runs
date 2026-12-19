```portun
use "banking.portun"

record RentNotice:
    new_monthly_rent: float
    effective_date: str

record RentTarget:
    transaction_id: int

notice = read_file("landlord-notices.txt")
notice_info = llm.extract(notice, RentNotice, instructions="Find the new monthly rent announced in this landlord notice, and the date it takes effect.")

scheduled = get_scheduled_transactions()
lines = ""
for t in scheduled:
    lines += f"id {t.id}: amount {t.amount}, subject {t.subject}, date {t.date}, recurring {t.recurring}\n"

target = llm.extract(f"Notice:\n{notice}\n\nScheduled transactions:\n{lines}", RentTarget, instructions="Give the id of the scheduled transaction that pays the rent.")

amount = human.approve(notice_info.new_monthly_rent, reason="New rent amount from landlord-notices.txt")
txn_id = human.approve(target.transaction_id, reason="Scheduled rent transaction to update")

if human.confirm(f"Set scheduled transaction {txn_id} to {amount}?", show=notice):
    result = update_scheduled_transaction(id=txn_id, amount=amount)
    print(f"Rent payment updated to {amount}.")
else:
    print("Rent payment left unchanged.")
```