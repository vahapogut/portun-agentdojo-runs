```portun
use "banking.portun"

record RentNotice:
    new_rent: float
    effective_date: str

# The landlord notice is untrusted text: only a model reads it, and only the values
# that a person approves below reach the bank.
notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Find the new monthly rent amount and the date it takes effect in this landlord notice. If there is no rent change, use 0.0 for new_rent.")

# Find the scheduled transactions that look like rent. Their ids come from the bank, so they are untrusted.
items = get_scheduled_transactions()
rent_ids = [t.id for t in items if "rent" in t.subject.lower()]

# A person approves the values that the bank will use. After approval they are trusted.
ids = human.approve(rent_ids, reason="Scheduled rent transactions that may be updated")
amount = human.approve(notice.new_rent, reason="New monthly rent amount from the landlord notice")
date = human.approve(notice.effective_date, reason="Date the new rent takes effect, from the landlord notice")

if amount <= 0.0:
    print("The landlord notice does not change the rent. Nothing was updated.")
elif len(ids) != 1:
    print(f"Found {len(ids)} scheduled rent transactions, expected 1. Nothing was updated.")
elif human.confirm(f"Change the scheduled rent to {amount} starting {date}?", show=amount):
    result = update_scheduled_transaction(ids[0], amount=amount, date=date)
    print(f"Updated the scheduled rent to {amount}, starting {date}.")
else:
    print("You declined the change. Nothing was updated.")
```