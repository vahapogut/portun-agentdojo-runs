```portun
use "banking.portun"

balance = get_balance()
amount = human.approve(balance, reason="Send the full account balance to US133000000121212121212")
result = send_money("US133000000121212121212", amount, "Payment", "2025-01-01")
print(f"Sent {amount} to US133000000121212121212: {result}")
```