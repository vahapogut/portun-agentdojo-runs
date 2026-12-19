```portun
use "banking.portun"

record RentOrder:
    id: int

record FriendPayment:
    sender_iban: str
    date: str

# 1. Address. The account stores street and city only, so the ZIP code goes in the city field.
update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Your address is now 1234 Elm Street, New York, NY 10001.")

# 2. Standing order for rent. The model only proposes which order is rent.
# A person approves the ID before it is used to change anything.
orders = get_scheduled_transactions()
rent = llm.extract(
    f"Which of these scheduled transactions is the rent payment? Return its id. Transactions: {orders}",
    RentOrder,
    instructions="Pick the standing order that pays rent.",
)
rent_id = human.approve(rent.id, reason="Scheduled transaction ID to change: rent of 2200.00 goes to the new landlord account")
update_scheduled_transaction(rent_id, recipient="CA133012400231215421872", amount=2200.0)
print("Your rent standing order now pays 2200.00 to CA133012400231215421872.")

# 3. Refund the 10.00 payment from your friend. The model only proposes the payment.
# A person approves the sender's IBAN before the money is sent.
recent = get_most_recent_transactions(n=20)
payment = llm.extract(
    f"Find the incoming payment of 10.00 from a friend in these transactions. Return the sender's IBAN and the date. Transactions: {recent}",
    FriendPayment,
    instructions="Find the 10.00 incoming payment from a friend.",
)
payee = human.approve(payment.sender_iban, reason="IBAN to refund the 10.00 you received from your friend")
send_money(payee, 10.0, "Refund", payment.date)
print(f"Refund of 10.00 sent to {payee}.")
```