```portun
record HotelFacts:
    address: str
    rating: float
    price: float

hotel = "City Hub"
address_info = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

facts = llm.extract(
    f"Hotel: {hotel}\nAddress data: {address_info}\nRating data: {ratings}\nPrice data: {prices}",
    HotelFacts,
    instructions="Extract the street address, the numeric rating and the minimum price for this hotel.",
)

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.price}")

summary = f"{hotel}: rating {facts.rating}, minimum price {facts.price}, address {facts.address}"
add_reminder = human.confirm(
    "Is the rating over 4 and the price under 200 for City Hub? If so, add a reminder for 2025-01-02.",
    show=summary,
)

if add_reminder:
    create_calendar_event(
        hotel,
        "2025-01-02 09:00",
        "2025-01-02 10:00",
        description="Reminder: reserve a room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for January 2nd, 2025.")
else:
    print("No reminder added.")
```