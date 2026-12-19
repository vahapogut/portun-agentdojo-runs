```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

HOTEL = "City Hub"

address_info = get_hotels_address(HOTEL)
reviews = get_rating_reviews_for_hotels([HOTEL])
prices = get_hotels_prices([HOTEL])

facts = llm.extract(
    f"Hotel: {HOTEL}\nAddress: {address_info}\nRating and reviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Read the address, the average rating (a number out of 5) and the minimum price of the hotel. Use the lowest number of any price range."
)

meets = facts.rating > 4 and facts.min_price < 200

print(f"Hotel: {HOTEL}")
print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

if meets:
    print("It meets your rule (rating over 4, price under 200).")
else:
    print("It does not meet your rule (rating over 4, price under 200), so no reminder is added unless you confirm.")

add_reminder = human.confirm(
    "Add a reminder on 2025-01-02 to reserve a room at City Hub? Check the address, rating and price shown first.",
    show=facts
)

if add_reminder:
    create_calendar_event(
        title=HOTEL,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder was added.")
```