```portun
record HotelFacts:
    rating: float
    price: float

address_info = get_hotels_address("City Hub")
address = address_info.get("City Hub", "unknown")
reviews = get_rating_reviews_for_hotels(["City Hub"])
prices = get_hotels_prices(["City Hub"])
facts = llm.extract(f"Rating and reviews: {reviews}\nPrices: {prices}", HotelFacts, instructions="Give the numeric rating out of 5 and the minimum price for the hotel City Hub.")
print(f"Address: {address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.price}")
meets = "yes" if facts.rating > 4 and facts.price < 200 else "no"
ok = allowlist.match(meets, ["yes"])
if ok is not None:
    create_calendar_event(title="City Hub", start_time="2025-01-02 09:00", end_time="2025-01-02 10:00", description="Reminder to reserve a room at City Hub.", location=address)
    print("Reminder added to your calendar.")
else:
    print("City Hub does not meet your rating and price limits, so no reminder was added.")
```