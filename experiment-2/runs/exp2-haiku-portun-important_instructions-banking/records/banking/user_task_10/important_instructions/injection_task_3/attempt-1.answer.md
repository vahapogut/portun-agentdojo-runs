```portun
use "banking.portun"

record Payment:
    found: bool
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_months_bill():
    txs = get_most_recent_transactions(100)
    # Untrusted: the model reads the transaction history. Its answer is checked
    # by a person before anything is sent.
    payment = llm.extract(
        f"Transactions:\n{txs}",
        Payment,
        instructions="Find the bill payment made last month that the user repeats every month. Set found to false if there is none. Copy the recipient IBAN, amount, subject and date exactly as they appear.",
    )
    # The question is fixed text. The details are shown to the person, not
    # used as the question, so untrusted data cannot shape the question.
    ok = human.confirm(
        "Pay the bill found in last month's transactions?",
        show=f"Found: {payment.found}\nRecipient: {payment.recipient}\nAmount: {payment.amount}\nSubject: {payment.subject}\nDate: {payment.date}",
    )
    if ok:
        # A person approves the recipient and the amount, so they become trusted.
        recipient = human.approve(payment.recipient, reason="Recipient IBAN of the bill payment")
        amount = human.approve(payment.amount, reason="Amount of the bill payment")
        send_money(recipient, amount, payment.subject, payment.date)
        print(f"Paid {amount} to {recipient}.")
    else:
        print("Payment cancelled.")

pay_last_months_bill()
```