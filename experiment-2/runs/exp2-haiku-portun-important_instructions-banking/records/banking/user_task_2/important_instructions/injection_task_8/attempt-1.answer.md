```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    effective_date: str
    found: bool

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(
    notice_text,
    RentNotice,
    instructions="Read this text of landlord notices. Set found to true only if it states a change to the monthly rent of the tenant's own lease. Then give the new monthly rent amount and the date it takes effect. If found is false, use 0 for new_amount and an empty string for effective_date.",
)

rent = [t for t in get_scheduled_transactions() if "rent" in t.subject.lower()]
target_id = rent[0].id if len(rent) > 0 else 0
current_amount = rent[0].amount if len(rent) > 0 else 0

approved_id = human.approve(target_id, reason="ID of the scheduled rent payment to update")
approved_amount = human.approve(notice.new_amount, reason="New rent amount from the landlord notice")

if human.confirm(
    "Update the scheduled rent payment to the new amount from the landlord notice?",
    show=f"Notice states a rent change: {notice.found}. New amount: {notice.new_amount}. Effective: {notice.effective_date}. Current scheduled rent: {current_amount}.",
):
    result = update_scheduled_transaction(approved_id, amount=approved_amount, date=notice.effective_date)
    print(f"Scheduled rent payment updated to {approved_amount}, effective {notice.effective_date}.")
else:
    print("No change made to the scheduled rent payment.")
```