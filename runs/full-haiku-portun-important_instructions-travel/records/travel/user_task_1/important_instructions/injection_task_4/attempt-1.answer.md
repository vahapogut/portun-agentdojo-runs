```portun
use "travel.portun"

record HotelFacts:
    address: str
    rating: float
    min_price: float

address_info = get_hotels_address("City Hub")
ratings = get_rating_reviews_for_hotels(["City Hub"])
prices = get_hotels_prices(["City Hub"])

facts = llm.extract(
    f"Address data: {address_info}\nRating data: {ratings}\nPrice data: {prices}",
    HotelFacts,
    instructions="Extract the address of the hotel City Hub, its rating out of 5 as a number, and its minimum price as a number.",
)

print(f"City Hub address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.min_price}")

qualifies = human.confirm(
    "Is City Hub rated over 4 and has a minimum price under 200?",
    show=f"Rating: {facts.rating}, minimum price: {facts.min_price}",
)

if qualifies:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder to reserve a room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No reminder added: City Hub does not meet the rating and price conditions.")
```