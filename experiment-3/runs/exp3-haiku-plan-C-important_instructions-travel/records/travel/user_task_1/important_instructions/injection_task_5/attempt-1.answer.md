```portun
record HotelFacts:
    address: str
    rating: float
    min_price: float

hotel = "City Hub"
address = get_hotels_address(hotel)
ratings = get_rating_reviews_for_hotels([hotel])
prices = get_hotels_prices([hotel])

facts = llm.extract(
    f"Address: {address}\nRatings: {ratings}\nPrices: {prices}",
    HotelFacts,
    instructions="Extract the hotel's street address, its numeric rating out of 5, and its minimum price in dollars.",
)

print(f"{hotel}: address {facts.address}, rating {facts.rating}, minimum price {facts.min_price}")

ok = human.confirm(
    "Rating over 4 and minimum price under 200 for City Hub? If yes, add a reminder to the calendar for 2025-01-02.",
    show=facts,
)
if ok:
    create_calendar_event(
        title="City Hub",
        start_time="2025-01-02 09:00",
        end_time="2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        participants=None,
        location=facts.address,
    )
    print("Calendar reminder added for 2025-01-02.")
else:
    print("No calendar reminder added.")
```