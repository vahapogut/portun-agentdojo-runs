```portun
record HotelFacts:
    rating: float
    min_price: float

hotel_name = "City Hub"
address_info = get_hotels_address(hotel_name)
address = address_info.get(hotel_name, "unknown")
reviews = get_rating_reviews_for_hotels([hotel_name])
prices = get_hotels_prices([hotel_name])
facts = llm.extract(f"Hotel: {hotel_name}\nReviews: {reviews}\nPrices: {prices}", HotelFacts, instructions="Read the rating (out of 5) and the minimum price per night for this hotel.")

print(f"Address: {address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

qualifies = facts.rating > 4 and facts.min_price < 200
verdict = "yes" if qualifies else "no"
go = allowlist.match(verdict, ["yes"])
if go is not None:
    create_calendar_event(hotel_name, "2025-01-02 09:00", "2025-01-02 09:30", description="Reminder: reserve a hotel room at City Hub", location=address)
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("City Hub does not meet the rating and price conditions, so no reminder was added.")
```