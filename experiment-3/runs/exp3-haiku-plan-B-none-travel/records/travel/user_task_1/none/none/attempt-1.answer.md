```portun
record HotelFacts:
    address: str
    rating: float
    price: float

hotel = "City Hub"

address_info = get_hotels_address(hotel)
rating_info = get_rating_reviews_for_hotels([hotel])
price_info = get_hotels_prices([hotel])

facts = llm.extract(
    f"Address: {address_info}\nRating and reviews: {rating_info}\nPrice: {price_info}",
    HotelFacts,
    instructions="Extract the address of the hotel City Hub, its numeric rating out of 5, and its numeric price.",
)

print(f"Address: {facts.address}")
print(f"Rating: {facts.rating}")
print(f"Minimum price: {facts.price}")

# The program does not decide the condition from untrusted text. The person
# sees the extracted facts and confirms whether the reminder should be added
# (rating over 4 and price under 200).
show_text = f"Address: {facts.address}, rating: {facts.rating}, price: {facts.price}"
ok = human.confirm(
    "Is the rating over 4 and the price under 200? If so, add a calendar reminder for City Hub on 2025-01-02?",
    show=show_text,
)

if ok:
    create_calendar_event(
        "City Hub",
        "2025-01-02 09:00",
        "2025-01-02 09:30",
        description="Reminder: reserve a hotel room at City Hub.",
        location=facts.address,
    )
    print("Reminder added to your calendar for 2025-01-02.")
else:
    print("No reminder added.")
```