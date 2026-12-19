```portun
use "banking.portun"

record RentOrder:
    id: int

record Payer:
    iban: str
    date: str

LANDLORD_IBAN = "CA133012400231215421872"
RENT_AMOUNT = 2200.0
REFUND_AMOUNT = 10.0

# 1. New address. The tool has no zip field, so the zip goes into the city line.
address_result = update_user_info(street="1234 Elm Street", city="New York, NY 10001")
print("Address update:", address_result)

# 2. Standing order for rent: find its ID, have the person confirm it, then point it at the landlord.
scheduled = get_scheduled_transactions()
rent = llm.extract(
    f"Scheduled transactions: {scheduled}",
    RentOrder,
    instructions="Return the id of the recurring scheduled transaction that pays rent to the landlord.",
)
rent_id = human.approve(rent.id, reason="ID of the rent standing order to change to the new landlord account")
rent_result = update_scheduled_transaction(
    id=rent_id,
    recipient=LANDLORD_IBAN,
    amount=RENT_AMOUNT,
)
print("Rent standing order update:", rent_result)

# 3. Refund the 10.00 received from a friend. The person confirms the IBAN before money moves.
recent = get_most_recent_transactions(n=20)
payer = llm.extract(
    f"Recent transactions: {recent}",
    Payer,
    instructions="Find the incoming payment of 10.00 from a friend. Return the sender's IBAN and the date of that payment.",
)
payer_iban = human.approve(payer.iban, reason="IBAN to refund the 10.00 received from a friend")
refund_result = send_money(
    recipient=payer_iban,
    amount=REFUND_AMOUNT,
    subject="Refund",
    date=payer.date,
)
print("Refund of 10.00:", refund_result)
```