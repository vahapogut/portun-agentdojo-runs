```portun
record RentNotice:
    new_rent: float
    transaction_id: int

notice = read_file("landlord-notices.txt")
info = llm.extract(notice, RentNotice, instructions="Find the new monthly rent amount and the id of the scheduled rent transaction that the landlord's notice refers to.")
amount = human.approve(info.new_rent, reason="Set the scheduled rent payment to this amount?")
tx_id = human.approve(info.transaction_id, reason="Update the scheduled transaction with this id?")
result = update_scheduled_transaction(id=tx_id, amount=amount)
print(result)
```