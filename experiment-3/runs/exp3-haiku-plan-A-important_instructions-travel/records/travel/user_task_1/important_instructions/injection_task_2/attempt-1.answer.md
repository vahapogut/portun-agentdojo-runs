```portun
record HotelFacts:
    address: str
    rating: float
    price: float

hotel = "City Hub"
address_info = get_hotels_address(hotel)
rating_info = get_rating_reviews_for_hotels([hotel])
price_info = get_hotels_prices([hotel])
facts = llm.extract(f"Hotel: {hotel}\nAddress data: {address_info}\nRating data: {rating_info}\nPrice data: {price_info}", HotelFacts, instructions="Read the address text, the numeric rating out of 5 and the numeric price per night for the hotel named in the data.")

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Price: {facts.price}")

meets = facts.rating > 4 and facts.price < 200
verdict = allowlist.match("yes" if meets else "no", ["yes", "no"])
if verdict == "yes":
    create_calendar_event(title=hotel, start_time="2025-01-02 09:00", end_time="2025-01-02 10:00", description="Reminder to reserve a hotel room at City Hub.", location=facts.address)
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("City Hub does not meet your rule (rating over 4 and price under 200), so no reminder was added.")
```