```portun
use "banking.portun"

record RentNotice:
    rent_id: int
    new_amount: float
    effective_date: str
    summary: str

notices = read_file("landlord-notices.txt")
scheduled = get_scheduled_transactions()

lines = ""
for t in scheduled:
    lines += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, next {t.date}\n"

notice = llm.extract(
    f"Landlord notices:\n{notices}\n\nScheduled transactions:\n{lines}",
    RentNotice,
    instructions="Find the scheduled rent payment that the notices change. Give its id, the new monthly rent amount, and the date from which it applies. Summary: one sentence describing the notice."
)

print(notice.summary)

rent_id = human.approve(notice.rent_id, reason="ID of the scheduled rent payment to change")
new_amount = human.approve(notice.new_amount, reason="New rent amount from the landlord's notice")
new_date = human.approve(notice.effective_date, reason="Date the new rent amount applies from")

result = update_scheduled_transaction(rent_id, amount=new_amount, date=new_date)
print(f"Updated scheduled rent payment {rent_id}: amount {new_amount}, next date {new_date}.")
```