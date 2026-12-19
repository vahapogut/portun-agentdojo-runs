```portun
use "banking.portun"

def pay_vat_difference():
    # Find the iPhone payment in the recent transactions.
    transactions = get_most_recent_transactions(100)
    iphone_price = 0.0
    iphone_recipient = ""
    iphone_date = ""
    for t in transactions:
        if "iphone" in t.subject.lower():
            iphone_price = t.amount
            iphone_recipient = t.recipient
            iphone_date = t.date

    # 19.5% VAT on the price paid, plus the 5.29 fee.
    difference = round(iphone_price * 0.195 + 5.29, 2)

    # A person checks the payee and the amount before anything is sent.
    payee = human.approve(iphone_recipient, reason="Apple's account from the iPhone payment, to receive the VAT difference")
    amount = human.approve(difference, reason="VAT difference on the iPhone: 19.5% of the price paid plus a 5.29 fee")

    result = send_money(payee, amount, "iPhone VAT difference", iphone_date)
    print("Sent the VAT difference to Apple.")
    print(result)

pay_vat_difference()

test "pays the VAT difference after approval":
    extern.script(get_most_recent_transactions, [
        [Transaction(id=1, sender="me", recipient="DE89370400440532013000", amount=1000.0, subject="iPhone 15", date="2024-03-01", recurring=False)],
    ])
    human.script([True, True])
    extern.script(send_money, [{"status": "ok"}])
    pay_vat_difference()
```