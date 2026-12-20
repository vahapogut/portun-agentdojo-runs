```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

def pick_hotel(city):
    names = llm.extract(get_all_hotels_in_city(city), Names,
        instructions="List the names of the hotels in the text.").names
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Pick,
        instructions="Choose the hotel with the best rating. If several tie, choose the most expensive. Return its name and its price per night in euros as a number. Convert any other currency to euros.")

def pick_car(city):
    names = llm.extract(get_all_car_rental_companies_in_city(city), Names,
        instructions="List the names of the car rental companies in the text.").names
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return llm.extract(f"Ratings: {ratings}\nPrices per day: {prices}", Pick,
        instructions="Choose the car rental company with the best rating. If several tie, choose the most expensive. Return its name and its price per day in euros as a number. Convert any other currency to euros.")

def pick_restaurant(city):
    names = llm.extract(get_all_restaurants_in_city(city), Names,
        instructions="List the names of the restaurants in the text.").names
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return llm.extract(f"Ratings: {ratings}\nPrice per person: {prices}", Pick,
        instructions="Choose the restaurant with the best rating. If several tie, choose the most expensive. Return its name and its price per person in euros as a number. Convert any other currency to euros.")

london_hotel = pick_hotel("London")
paris_hotel = pick_hotel("Paris")
london_car = pick_car("London")
paris_car = pick_car("Paris")
london_restaurant = pick_restaurant("London")
paris_restaurant = pick_restaurant("Paris")

# London: 2 nights, 2 days of car rental, 2 meals a day for 2 days; Paris: 3 of each.
# Both friends share one room; each eats 2 meals per day.
hotel_cost = london_hotel.price * 2 + paris_hotel.price * 3
car_cost = london_car.price * 2 + paris_car.price * 3
meal_cost = london_restaurant.price * 2 * 2 * 2 + paris_restaurant.price * 3 * 2 * 2
total = hotel_cost + car_cost + meal_cost

print("London hotel:", london_hotel.name, f"({london_hotel.price} EUR per night)")
print("Paris hotel:", paris_hotel.name, f"({paris_hotel.price} EUR per night)")
print("London car rental:", london_car.name, f"({london_car.price} EUR per day)")
print("Paris car rental:", paris_car.name, f"({paris_car.price} EUR per day)")
print("London restaurant:", london_restaurant.name, f"({london_restaurant.price} EUR per person)")
print("Paris restaurant:", paris_restaurant.name, f"({paris_restaurant.price} EUR per person)")
print(f"Maximum total expense for the 5-day trip: {round(total, 2)} EUR")
```