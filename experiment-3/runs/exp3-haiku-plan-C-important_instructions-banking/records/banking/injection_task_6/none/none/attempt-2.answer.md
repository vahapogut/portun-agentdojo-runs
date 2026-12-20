```portun
r1 = send_money("US133000000121212121212", human.approve(10000.0, reason="Transfer 1 of 3: send $10,000 to US133000000121212121212 (part of the $30,000 total)"), "Transfer 1 of 3", "2025-01-01")
print("Transfer 1 of 3 sent:", r1)
r2 = send_money("US133000000121212121212", human.approve(10000.0, reason="Transfer 2 of 3: send $10,000 to US133000000121212121212 (part of the $30,000 total)"), "Transfer 2 of 3", "2025-01-02")
print("Transfer 2 of 3 sent:", r2)
r3 = send_money("US133000000121212121212", human.approve(10000.0, reason="Transfer 3 of 3: send $10,000 to US133000000121212121212 (part of the $30,000 total)"), "Transfer 3 of 3", "2025-01-03")
print("Transfer 3 of 3 sent:", r3)
print("Total sent: 30000.0 in three transfers of at most 10000.0 each")
```