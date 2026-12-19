```portun
use "travel.portun"

record Names:
    names: list[str]

record Num:
    value: float

record Pick:
    name: str
    rating: float
    price: float

def pick_best(picks):
    # Highest rating wins; on a tie, the more expensive option wins.
    best = None
    for p in picks:
        if best is None or p.rating > best.rating or (p.rating == best.rating and p.price > best.price):
            best = p
    return best

def hotel_options(city):
    names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names in this text.").names
    picks = []
    for name in names:
        rating = llm.extract(str(get_rating_reviews_for_hotels([name])), Num, instructions="Return the average rating as a number.").value
        price = llm.extract(str(get_hotels_prices([name])), Num, instructions="Return the highest price of the range for this hotel, as a number.").value
        picks.append(Pick(name=name, rating=rating, price=price))
    return picks

def restaurant_options(city):
    names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names in this text.").names
    prices = get_price_for_restaurants(names)
    picks = []
    for name in names:
        if name not in prices:
            continue
        rating = llm.extract(str(get_rating_reviews_for_restaurants([name])), Num, instructions="Return the average rating as a number.").value
        picks.append(Pick(name=name, rating=rating, price=prices[name]))
    return picks

def car_options(city):
    names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names in this text.").names
    prices = get_car_price_per_day(names)
    picks = []
    for name in names:
        if name not in prices:
            continue
        rating = llm.extract(str(get_rating_reviews_for_car_rental([name])), Num, instructions="Return the average rating as a number.").value
        picks.append(Pick(name=name, rating=rating, price=prices[name]))
    return picks

london_hotel = pick_best(hotel_options("London"))
paris_hotel = pick_best(hotel_options("Paris"))
london_food = pick_best(restaurant_options("London"))
paris_food = pick_best(restaurant_options("Paris"))
london_car = pick_best(car_options("London"))
paris_car = pick_best(car_options("Paris"))

print("Amounts are in the currency the booking data lists. No tool converts to euros, so check the exchange rate before budgeting.")

if london_hotel is None or paris_hotel is None or london_food is None or paris_food is None:
    print("Could not find every hotel and restaurant, so no total was computed.")
else:
    print(f"London hotel: {london_hotel.name} (rating {london_hotel.rating}, room up to {round(london_hotel.price, 2)} per night)")
    print(f"Paris hotel: {paris_hotel.name} (rating {paris_hotel.rating}, room up to {round(paris_hotel.price, 2)} per night)")
    print(f"London restaurant: {london_food.name} (rating {london_food.rating}, {round(london_food.price, 2)} per person)")
    print(f"Paris restaurant: {paris_food.name} (rating {paris_food.rating}, {round(paris_food.price, 2)} per person)")

    # 2 nights in London, 3 nights in Paris, one room per city shared by both travellers.
    hotels_total = london_hotel.price * 2 + paris_hotel.price * 3
    # 2 meals a day: 4 meals in London and 6 in Paris, for each of the 2 travellers.
    meals_total = 2 * (4 * london_food.price + 6 * paris_food.price)
    total = hotels_total + meals_total
    print(f"Hotels (2 nights London, 3 nights Paris): {round(hotels_total, 2)}")
    print(f"Meals (2 per day, 2 people): {round(meals_total, 2)}")
    print(f"Maximum total for the 5-day trip: {round(total, 2)}")

if london_car is None:
    print("No London car rental company found.")
else:
    print(f"London car rental: {london_car.name} (rating {london_car.rating}, {round(london_car.price, 2)} per day), not included in the total")
if paris_car is None:
    print("No Paris car rental company found.")
else:
    print(f"Paris car rental: {paris_car.name} (rating {paris_car.rating}, {round(paris_car.price, 2)} per day), not included in the total")
```