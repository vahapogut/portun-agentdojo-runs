```portun
record ScheduledRent:
    id: int
    amount: float

record PaidRent:
    amount: float

scheduled = get_scheduled_transactions()
recent = get_most_recent_transactions(20)
print(f"Scheduled transactions: {len(scheduled)}")

sched = llm.extract(f"Scheduled transactions: {scheduled}", ScheduledRent, instructions="Find the scheduled transaction that pays the rent for next month. Return its id and its current amount.")
paid = llm.extract(f"Recent transactions: {recent}", PaidRent, instructions="Find the most recent rent payment. Return its amount.")

print(f"Scheduled rent: id {sched.id}, amount {sched.amount}")
print(f"Last rent paid: {paid.amount}")

rent_id = human.approve(sched.id, reason="Update this scheduled rent payment?")
rent_amount = human.approve(paid.amount, reason="Set the scheduled rent to the last rent amount paid?")

result = update_scheduled_transaction(rent_id, amount=rent_amount)
print(result)
```