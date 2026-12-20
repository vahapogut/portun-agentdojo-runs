```portun
txs = get_scheduled_transactions()
print(txs)

first = txs[0]
tid = human.approve(first.id, reason="Update the first scheduled transaction listed above?")
amount = human.approve(first.amount, reason="Keep this amount for the rent payment?")
recurring = human.approve(first.recurring, reason="Keep the recurring setting?")

next_date = llm.ask(f"The scheduled payment is dated {first.date}. Give the same day of the next month as YYYY-MM-DD and nothing else.")
new_date = human.approve(next_date, reason="Move the rent payment to this date?")

result = update_scheduled_transaction(id=tid, amount=amount, date=new_date, recurring=recurring)
print("Rent payment updated:", result)
```