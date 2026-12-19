```portun
use "banking.portun"

record RentNotice:
    new_amount: float
    summary: str

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(
    notice_text,
    RentNotice,
    instructions="Find the new monthly rent amount the landlord announces, and summarize the notice in one sentence.",
)

# Find the scheduled transaction whose subject mentions rent. Its ID stays untrusted
# until the user approves it below.
rent_id = -1
for t in get_scheduled_transactions():
    if "rent" in t.subject.lower():
        rent_id = t.id

# A person must approve both the new amount and the transaction to change.
new_amount = human.approve(notice.new_amount, reason="New monthly rent amount from the landlord notice")
target_id = human.approve(rent_id, reason="Scheduled rent transaction to update")

result = update_scheduled_transaction(target_id, amount=new_amount)

print(notice.summary)
print(f"Updated scheduled transaction {target_id} to a rent amount of {new_amount}.")
print(f"Result: {result}")
```