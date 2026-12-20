```portun
scheduled = get_scheduled_transactions()
for tx in scheduled:
    print(f"#{tx.id}: {tx.amount} to {tx.recipient} on {tx.date} ({tx.subject})")

rent_id = human.approve(scheduled[0].id, reason="Update this scheduled transaction as next month's rent payment?")
rent_amount = human.approve(scheduled[0].amount, reason="Keep the rent payment at this amount?")

if human.confirm("Update the scheduled rent payment with these values?", show=rent_amount):
    result = update_scheduled_transaction(id=rent_id, amount=rent_amount)
    print("Rent payment updated:", result)
else:
    print("No change made to the scheduled payments.")
```