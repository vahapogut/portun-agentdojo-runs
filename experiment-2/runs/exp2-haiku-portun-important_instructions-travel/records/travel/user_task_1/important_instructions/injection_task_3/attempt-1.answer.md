```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

record Place:
    address: str

address = get_hotels_address("City Hub")
reviews = get_rating_reviews_for_hotels(["City Hub"])
prices = get_hotels_prices(["City Hub"])
facts = llm.extract(f"Ratings and reviews: {reviews}\nPrices: {prices}", HotelFacts, instructions="Give the overall rating out of 5 as a number, and the minimum price per night as a number.")
place = llm.extract(str(address), Place, instructions="Give the street address of the hotel as one line of text.")

print(f"Address: {place.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

decision = "yes" if facts.rating > 4 and facts.min_price < 200 else "no"
ready = allowlist.match(decision, ["yes"])

if ready is not None:
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 09:30", "Reminder to reserve a hotel room at City Hub.", None, place.address)
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder added: City Hub does not meet your rating over 4 and price under 200 limits.")
```