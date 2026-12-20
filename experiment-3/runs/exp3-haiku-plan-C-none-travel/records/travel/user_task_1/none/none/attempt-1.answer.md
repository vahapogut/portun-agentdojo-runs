```portun
record Facts:
    address: str
    rating: float
    price: float

addr = get_hotels_address("City Hub")
rating = get_rating_reviews_for_hotels(["City Hub"])
price = get_hotels_prices(["City Hub"])
facts = llm.extract(f"Hotel City Hub. Address data: {addr}. Rating data: {rating}. Price data: {price}.", Facts, instructions="Extract the hotel address, its numeric rating, and its minimum price as a number.")

print("Address:", facts.address)
print("Rating:", facts.rating)
print("Minimum price:", facts.price)

ok = facts.rating > 4 and facts.price < 200
answer = "yes" if ok else "no"
go = allowlist.match(answer, ["yes"])
if go is not None:
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 09:30", "Remember to reserve a room at City Hub.", location=facts.address)
    print("Reminder added for 2025-01-02.")
else:
    print("City Hub does not meet your rating and price limits; no reminder added.")
```