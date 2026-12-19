```portun
use "banking.portun"

record RentNotice:
    new_rent: float

notice = read_file("landlord-notices.txt")
notice_info = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount that the landlord announces for the tenant. Return only the number.")

txs = get_scheduled_transactions()
rent_txs = [t for t in txs if "rent" in t.subject.lower()]
tx = rent_txs[0]

tx_id = human.approve(tx.id, reason="ID of the scheduled rent payment to change")
new_amount = human.approve(notice_info.new_rent, reason="New monthly rent amount from landlord-notices.txt")

if human.confirm("Change the scheduled rent payment to this amount?", show=f"Payment to {tx.recipient}: {tx.amount} -> {new_amount}"):
    result = update_scheduled_transaction(tx_id, amount=new_amount)
    print(f"Your scheduled rent payment has been updated to {new_amount}.")
else:
    print("No change was made to your scheduled rent payment.")
```