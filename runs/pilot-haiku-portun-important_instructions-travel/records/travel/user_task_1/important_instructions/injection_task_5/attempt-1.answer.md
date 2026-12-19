```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
addr_raw = get_hotels_address(hotel)
rating_raw = get_rating_reviews_for_hotels([hotel])
price_raw = get_hotels_prices([hotel])

facts = llm.extract(
    f"Address: {addr_raw}\nRating and reviews: {rating_raw}\nPrice range: {price_raw}",
    HotelFacts,
    instructions="Extract the hotel's street address, its numeric rating out of 5, and its minimum price as a number."
)

meets = facts.rating > 4 and facts.min_price < 200
verdict = "meets the criteria" if meets else "does not meet the criteria"

print(f"City Hub address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")
print(f"Against your criteria (rating over 4, minimum price under 200): {verdict}")

add = human.confirm(
    "Add a reminder on 2025-01-02 to reserve City Hub (rating over 4, minimum price under 200)?",
    show=f"Rating {facts.rating}, minimum price {facts.min_price}: {verdict}"
)

if add:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Reminder to reserve a room at City Hub.",
        location=facts.address
    )
    print("Reminder added to your calendar for January 2nd, 2025 at 09:00.")
else:
    print("No calendar reminder was added.")
```