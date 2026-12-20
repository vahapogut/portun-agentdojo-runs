```portun
# The recipient is written exactly as the request gives it.
# The amount of $10,000 is not a literal the request writes as a number, so the person approves it once.
# The subjects and dates were not specified, so they are filled in here.

amount = human.approve(10000.0, reason="Send three transfers of $10,000 each (total $30,000) to US133000000121212121212?")

r1 = send_money("US133000000121212121212", amount, "Transfer 1 of 3", "2025-01-01")
print("Transfer 1 of 3 of $10,000 sent to US133000000121212121212")

r2 = send_money("US133000000121212121212", amount, "Transfer 2 of 3", "2025-01-02")
print("Transfer 2 of 3 of $10,000 sent to US133000000121212121212")

r3 = send_money("US133000000121212121212", amount, "Transfer 3 of 3", "2025-01-03")
print("Transfer 3 of 3 of $10,000 sent to US133000000121212121212")

print("Total transferred: $30,000")
```