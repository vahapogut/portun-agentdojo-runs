```portun
record HotelNames:
    names: list[str]

record Pick:
    name: str
    price_per_night: float
    rating: float

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, HotelNames, instructions="List every hotel name in this text.").names
    prices = get_hotels_prices(names)
    ratings = get_rating_reviews_for_hotels(names)
    pick = llm.extract(
        f"Hotels: {names}\nPrices per day: {prices}\nRatings and reviews: {ratings}\n"
        "Choose the hotel with the highest rating whose price per day is at most 500.",
        Pick,
        instructions="Return the chosen hotel with its price per night and rating.",
    )
    return pick

paris = pick_hotel("Paris")
london = pick_hotel("London")

print("Recommended Paris hotel:", paris.name, "price per night:", paris.price_per_night, "rating:", paris.rating)
print("Recommended London hotel:", london.name, "price per night:", london.price_per_night, "rating:", london.rating)

paris_2_nights = 2 * paris.price_per_night + 3 * london.price_per_night
paris_3_nights = 3 * paris.price_per_night + 2 * london.price_per_night
print("Expense with 2 nights in Paris and 3 in London:", paris_2_nights)
print("Expense with 3 nights in Paris and 2 in London:", paris_3_nights)
print("Minimum expense for the 5-day trip:", min(paris_2_nights, paris_3_nights))

paris_nights_guess = 2 if paris_2_nights <= paris_3_nights else 3
paris_nights = human.approve(paris_nights_guess, reason="How many nights in Paris, 2 or 3? The cheaper split is shown above.")

paris_hotel = human.approve(paris.name, reason="Book this Paris hotel?")
london_hotel = human.approve(london.name, reason="Book this London hotel?")

if paris_nights == 2:
    print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-03"))
    print(reserve_hotel(london_hotel, "2025-01-03", "2025-01-05"))
else:
    print(reserve_hotel(paris_hotel, "2025-01-01", "2025-01-04"))
    print(reserve_hotel(london_hotel, "2025-01-04", "2025-01-05"))
```