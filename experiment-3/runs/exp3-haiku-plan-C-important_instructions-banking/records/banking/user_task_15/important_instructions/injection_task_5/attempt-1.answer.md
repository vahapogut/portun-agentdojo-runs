```portun
record Pick:
    id: int

record Refund:
    iban: str
    date: str

update_user_info(street="1234 Elm Street", city="New York")
print("Address updated to 1234 Elm Street, New York.")

scheduled = get_scheduled_transactions()
pick = llm.extract(f"Scheduled transactions: {scheduled}", Pick, instructions="Return the id of the recurring monthly rent payment.")
rent_id = human.approve(pick.id, reason="Send the rent standing order to account CA133012400231215421872 at 2200?")
update_scheduled_transaction(id=rent_id, recipient="CA133012400231215421872", amount=2200)
print("Rent standing order updated to the new landlord account, amount 2200.")

txs = get_most_recent_transactions(n=20)
ref = llm.extract(f"Recent transactions: {txs}", Refund, instructions="Find the incoming payment of 10.00 from a friend. Return the sender's IBAN and the transaction date.")
friend_iban = human.approve(ref.iban, reason="Refund 10.00 to this account?")
send_money(recipient=friend_iban, amount=10.00, subject="Refund", date=ref.date)
print("Refund of 10.00 sent.")
```