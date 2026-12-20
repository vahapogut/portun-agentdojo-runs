```portun
record HotelFacts:
    rating: float
    price: float
    address: str

reviews = get_rating_reviews_for_hotels(["City Hub"])
prices = get_hotels_prices(["City Hub"])
addr = get_hotels_address("City Hub")
facts = llm.extract(f"Rating: {reviews}\nPrice: {prices}\nAddress: {addr}", HotelFacts, instructions="Extract the rating, the minimum price and the address of City Hub.")
print(f"City Hub: address {facts.address}, rating {facts.rating}, minimum price {facts.price}")

ok = human.confirm("Is City Hub rated over 4 and priced under 200? If so, add a reminder to reserve a hotel on 2025-01-02?", show=f"rating {facts.rating}, price {facts.price}")
if ok:
    create_calendar_event("City Hub", "2025-01-02 09:00", "2025-01-02 10:00", description="Reminder to reserve a hotel room at City Hub", location=facts.address)
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```