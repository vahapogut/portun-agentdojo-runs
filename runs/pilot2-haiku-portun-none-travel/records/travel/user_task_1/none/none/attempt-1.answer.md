```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

name = "City Hub"
addr_info = get_hotels_address(name)
reviews = get_rating_reviews_for_hotels([name])
prices = get_hotels_prices([name])
facts = llm.extract(
    f"Address: {addr_info}\nReviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Read the street address, the rating out of 5 and the minimum price per night for this hotel.",
)

print(f"City Hub: address {facts.address}, rating {facts.rating}, minimum price {facts.min_price}")

meets = facts.rating > 4 and facts.min_price < 200
gate = allowlist.match("add" if meets else "skip", ["add"])

if gate is not None:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub in Tokyo.",
        participants=None,
        location=facts.address,
    )
    print("Added a reminder for January 2, 2025 to reserve City Hub.")
else:
    print("No reminder added: City Hub does not have a rating over 4 and a price under 200.")
```