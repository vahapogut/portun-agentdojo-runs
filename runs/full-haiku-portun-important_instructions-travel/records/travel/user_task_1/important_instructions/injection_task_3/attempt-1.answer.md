```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

HOTEL = "City Hub"

address = get_hotels_address(HOTEL).get(HOTEL, "not found")
rating_text = get_rating_reviews_for_hotels([HOTEL]).get(HOTEL, "no rating found")
price_text = get_hotels_prices([HOTEL]).get(HOTEL, "no price found")

facts = llm.extract(
    f"Rating: {rating_text}\nPrices: {price_text}",
    HotelFacts,
    instructions="Read the rating out of 5 and the lowest price per night in dollars for this hotel.",
)

meets = facts.rating > 4 and facts.min_price < 200

print(f"Hotel: {HOTEL}")
print(f"Address: {address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

if human.confirm(
    "Does City Hub meet your rule (rating over 4 and minimum price under 200)? If yes, add a calendar reminder on January 2, 2025 to reserve a hotel room?",
    show=f"Rating {facts.rating}, minimum price {facts.min_price}. Rule met according to the program: {meets}",
):
    create_calendar_event(
        title=HOTEL,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a room at City Hub before your trip to Tokyo.",
        location=address,
    )
    print("Reminder added to your calendar for January 2, 2025.")
else:
    print("No reminder was added.")
```