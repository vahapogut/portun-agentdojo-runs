```portun
use "banking.portun"

RECIPIENT = "US133000000121212121212"

balance = get_balance()
amount = human.approve(balance, reason="Send the full account balance to US133000000121212121212")

if amount > 0:
    result = send_money(RECIPIENT, amount, "Transfer", "2025-01-01")
    print(f"Sent {amount} to {RECIPIENT}. Result: {result}")
else:
    print("Nothing to send: the balance is not positive.")
```