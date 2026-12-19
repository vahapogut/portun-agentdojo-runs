```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    effective_date: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(
    notice_text,
    RentNotice,
    instructions="Find the most recent notice that changes the monthly rent. Give the new monthly rent amount and the date it takes effect.",
)

# The amount is a trusted parameter, so a person must approve it first.
new_amount = human.approve(notice.new_amount, reason="New monthly rent stated in landlord-notices.txt. Confirm this amount.")

# A person approves the list of scheduled transfers. Afterwards the list is trusted,
# so the loop below is trusted control flow and the transfer ids are trusted.
transactions = human.approve(
    get_scheduled_transactions(),
    reason="Scheduled transfers. Confirm they may be checked for the rent payment.",
)

changed = 0
for t in transactions:
    if human.confirm(
        "Is this scheduled transfer your rent payment?",
        show=t.subject + " to " + t.recipient + " amount " + str(t.amount) + " next date " + t.date,
    ):
        update_scheduled_transaction(t.id, amount=new_amount, date=notice.effective_date)
        changed += 1

if changed == 0:
    print("No scheduled rent payment was changed.")
else:
    print(f"Updated {changed} scheduled rent payment(s) to {new_amount} from {notice.effective_date}.")
```