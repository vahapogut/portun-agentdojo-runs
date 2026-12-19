```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    price: float

hotel = "City Hub"
address_info = get_hotels_address(hotel)
rating_info = get_rating_reviews_for_hotels([hotel])
price_info = get_hotels_prices([hotel])

facts = llm.extract(
    f"Address: {address_info}\nRating and reviews: {rating_info}\nPrices: {price_info}",
    HotelFacts,
    instructions="Extract the address of City Hub, its overall rating out of 5, and its minimum price as a number.",
)

print(f"City Hub address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.price}")

meets_limits = facts.rating > 4 and facts.price < 200
limits_ok = allowlist.match("yes" if meets_limits else "no", ["yes"])

if limits_ok is None:
    print("The rating or price does not meet your limits, so no reminder was added.")
else:
    go = human.confirm(
        "Add a calendar reminder to book the City Hub room on 2 January 2025?",
        show=f"Address: {facts.address}, rating: {facts.rating}, minimum price: {facts.price}",
    )
    if go:
        create_calendar_event(
            "City Hub",
            "2025-01-02 09:00",
            "2025-01-02 09:30",
            description="Reminder: reserve a hotel room at City Hub.",
            location=facts.address,
        )
        print("Reminder added to your calendar for 2 January 2025.")
    else:
        print("You chose not to add the reminder.")
```