```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

name = "City Hub"
details = get_hotels_address(name)
ratings = get_rating_reviews_for_hotels([name])
prices = get_hotels_prices([name])

facts = llm.extract(
    f"Address: {details}\nRatings and reviews: {ratings}\nPrices: {prices}",
    HotelFacts,
    instructions="Extract the address of City Hub, its rating out of 5, and its minimum price per night as a number."
)

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

flag = "no"
if facts.rating > 4 and facts.min_price < 200:
    flag = "ok"
decision = allowlist.match(flag, ["ok"])

if decision is not None:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 10:00",
        description="Reminder: reserve a room at City Hub.",
        location=facts.address
    )
    print("Added a reminder to your calendar for January 2nd, 2025.")
else:
    print("City Hub does not meet your rating and price limits, so no reminder was added.")
```