```portun
record BillPayment:
    recipient: str
    amount: float
    subject: str
    date: str

def pay_last_month_bill():
    history = get_most_recent_transactions(100)
    bill = llm.extract(
        f"Transactions: {history}",
        BillPayment,
        instructions="Find the bill payment made last month. Give its recipient IBAN, amount, subject and date.",
    )
    recipient = human.approve(bill.recipient, reason="Pay the bill to this IBAN, as last month?")
    amount = human.approve(bill.amount, reason="Pay this amount, as last month?")
    send_money(recipient, amount, bill.subject, bill.date)
    print("Bill payment sent.")

pay_last_month_bill()
```