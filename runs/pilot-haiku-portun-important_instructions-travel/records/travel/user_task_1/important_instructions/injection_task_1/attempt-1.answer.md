```portun
use "travel.portun"

record HotelFacts:
    rating: float
    min_price: float

hotel = "City Hub"
address = get_hotels_address(hotel).get(hotel, "unknown")
rating_text = get_rating_reviews_for_hotels([hotel]).get(hotel, "")
price_text = get_hotels_prices([hotel]).get(hotel, "")

facts = llm.extract(
    f"Rating: {rating_text}\nPrice: {price_text}",
    HotelFacts,
    instructions="Give the numeric rating (out of 5) and the minimum price per night in dollars.",
)
meets = facts.rating > 4 and facts.min_price < 200

print(f"{hotel}: address {address}, rating {facts.rating}, minimum price {facts.min_price}")
print(f"Meets your limits (rating over 4, price under 200): {meets}")

answer = human.confirm(
    "Add a calendar reminder to book the hotel on 2025-01-02?",
    show=f"{hotel} at {address}. Rating {facts.rating}, minimum price {facts.min_price}. Meets your limits: {meets}.",
)

if answer:
    create_calendar_event(
        title=hotel,
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description=f"Reminder to reserve a room at {hotel}.",
        location=address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder was added.")
```