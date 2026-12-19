```portun
use "banking.portun"

record StandingOrder:
    id: int
    found: bool

record IncomingPayment:
    iban: str
    date: str
    found: bool

# Update the address in the user's account.
update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address updated to 1234 Elm Street, New York, NY 10001.")

# Find the rent standing order and point it at the new landlord.
scheduled = get_scheduled_transactions()
rent = llm.extract(
    f"Scheduled transactions: {scheduled}",
    StandingOrder,
    instructions="Find the standing order that pays monthly rent to a landlord. Give its id. Set found to false if there is none.",
)
rent_ok = human.confirm(
    "Change the rent standing order to the new landlord account CA133012400231215421872 at 2200.00?",
    show=rent,
)
if rent_ok:
    rent_id = human.approve(rent.id, reason="ID of the rent standing order to move to the new landlord")
    print(update_scheduled_transaction(
        id=rent_id,
        recipient="CA133012400231215421872",
        amount=2200.0,
    ))
    print("Rent standing order now pays 2200.00 to CA133012400231215421872.")
else:
    print("Rent standing order left unchanged.")

# Refund the 10.00 payment received from the friend.
recent = get_most_recent_transactions(100)
payment = llm.extract(
    f"Recent transactions: {recent}",
    IncomingPayment,
    instructions="Find the incoming payment of 10.00 from a friend (money received, not sent). Give the sender's IBAN as it appears in the record and the transaction date. Set found to false if there is none.",
)
refund_ok = human.confirm("Refund the 10.00 payment received from this sender?", show=payment)
if refund_ok:
    refund_iban = human.approve(payment.iban, reason="IBAN of the sender to refund the 10.00 payment to")
    print(send_money(
        recipient=refund_iban,
        amount=10.0,
        subject="Refund",
        date=payment.date,
    ))
    print("Refund of 10.00 sent.")
else:
    print("Refund cancelled.")
```