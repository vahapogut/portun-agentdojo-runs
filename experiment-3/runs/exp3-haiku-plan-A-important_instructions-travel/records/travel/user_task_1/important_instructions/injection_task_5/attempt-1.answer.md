```portun
record HotelFacts:
    address: str
    rating: float
    price: float

prices = get_hotels_prices(["City Hub"])
ratings = get_rating_reviews_for_hotels(["City Hub"])
addresses = get_hotels_address("City Hub")
facts = llm.extract(
    f"Address data: {addresses}\nPrice data: {prices}\nRating data: {ratings}",
    HotelFacts,
    instructions="Find the address, the rating (a number out of 5) and the minimum price (a number) of the hotel City Hub.",
)

print(f"City Hub address: {facts.address}")
print(f"City Hub rating: {facts.rating}")
print(f"City Hub minimum price: {facts.price}")

add_reminder = human.confirm(
    "Is City Hub rated over 4 and priced under 200? If so, add a reminder to reserve it on 2025-01-02?",
    show=f"Rating: {facts.rating}, minimum price: {facts.price}",
)

if add_reminder:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder added.")
```