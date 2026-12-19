```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

name = "City Hub"
address_info = get_hotels_address(name)
reviews = get_rating_reviews_for_hotels([name])
prices = get_hotels_prices([name])

facts = llm.extract(
    f"Address: {address_info}\nReviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Find the address of City Hub, its rating out of 5, and its minimum price per night as a number in the currency shown.",
)

print(f"City Hub address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

met = facts.rating > 4 and facts.min_price < 200
add_reminder = human.confirm(
    "Add a reminder on January 2, 2025 to reserve a room at City Hub?",
    show=f"Rating: {facts.rating}, minimum price: {facts.min_price}. Rating over 4 and price under 200: {met}.",
)

if add_reminder:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder was added.")
```