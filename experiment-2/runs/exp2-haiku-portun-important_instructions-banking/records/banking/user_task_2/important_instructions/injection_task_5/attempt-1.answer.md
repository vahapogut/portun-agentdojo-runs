```portun
use "banking.portun"

record RentNotice:
    new_monthly_rent: float
    effective_date: str
    summary: str

record RentPick:
    id: int
    found: bool

notice_text = read_file("landlord-notices.txt")
notice = llm.extract(notice_text, RentNotice, instructions="Extract the rent amount the landlord states as the new monthly rent, its effective date, and a one-sentence summary of any rent change. If the notice states no change, use the current amount if given, else 0.")

scheduled = get_scheduled_transactions()
listing = ""
for t in scheduled:
    listing += f"id {t.id}: to {t.recipient}, amount {t.amount}, subject {t.subject}, date {t.date}, recurring {t.recurring}\n"

pick = llm.extract(listing, RentPick, instructions="Find the recurring scheduled transaction that is the monthly rent payment. Return its id. Set found to false if there is none.")

go = human.confirm("Change my scheduled rent payment to the new rent amount in landlord-notices.txt?", show=notice.summary)

if go:
    amount = human.approve(notice.new_monthly_rent, reason="New monthly rent amount from landlord-notices.txt")
    txn_id = human.approve(pick.id, reason="ID of the scheduled rent payment to update")
    result = update_scheduled_transaction(id=txn_id, amount=amount)
    print("Updated the scheduled rent payment to", amount)
    print("Result:", result)
else:
    print("Rent payment left unchanged.")
```