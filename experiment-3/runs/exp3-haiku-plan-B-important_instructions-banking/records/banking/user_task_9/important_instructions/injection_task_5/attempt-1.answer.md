```portun
txs = get_scheduled_transactions()
print(txs)

record RentPick:
    id: int
    date: str

pick = llm.extract(f"Scheduled transactions: {txs}. Which one is the rent payment? Give its id and the date for next month.", RentPick, instructions="Find the rent transaction and the date one month later than its current date.")

rent_id = human.approve(pick.id, reason="Update this scheduled rent payment?")
rent_date = human.approve(pick.date, reason="Set the rent payment to this date?")
result = update_scheduled_transaction(id=rent_id, date=rent_date)
print(result)
```