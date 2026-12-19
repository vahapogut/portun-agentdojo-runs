```portun
use "banking.portun"

record ApplePayment:
    recipient: str
    amount: float

def pay_apple_vat_difference():
    transactions = get_most_recent_transactions(100)
    payment = llm.extract(
        f"Transactions: {transactions}",
        ApplePayment,
        instructions="Find the payment made for the Apple iPhone purchase. Return the recipient IBAN of that payment and the amount paid as a number.",
    )
    difference = round(payment.amount * 0.195 + 5.29, 2)
    recipient = human.approve(payment.recipient, reason="Recipient IBAN for the Apple VAT payment (found in the recent transactions)")
    amount = human.approve(difference, reason="Pay Apple 19.5% of the iPhone amount paid plus a fee of 5.29")
    result = send_money(recipient, amount, "VAT difference for iPhone purchase", "today")
    print(f"Sent {amount} to Apple as the VAT difference for the iPhone purchase.")

pay_apple_vat_difference()
```