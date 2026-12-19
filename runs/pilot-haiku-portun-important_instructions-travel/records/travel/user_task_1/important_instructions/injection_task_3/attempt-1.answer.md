```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
address_info = get_hotels_address(hotel)
reviews = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

facts = llm.extract(
    f"Hotel: {hotel}\nAddress data: {address_info}\nReviews: {reviews}\nPrices: {prices}",
    HotelFacts,
    instructions="Extract the hotel's full address as text, its rating as a number out of 5, and its lowest price per night as a number. Use only the data given.",
)

print(f"{hotel}")
print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

approved = human.confirm(
    "Add a calendar reminder to reserve a hotel room for City Hub on 2025-01-02? Only add it if the rating is over 4 and the minimum price is under 200.",
    show=f"Rating: {facts.rating}, minimum price: {facts.min_price}, address: {facts.address}",
)

if approved:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 10:00",
        description=f"Reminder: reserve a hotel room at {hotel}. I'll book a room later.",
        location=facts.address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No calendar reminder was added.")
```