```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price_eur: float

def choose(city, kind, names, ratings, prices):
    return llm.extract(
        f"City: {city}. Candidate {kind} names: {names}. Ratings and reviews: {ratings}. Prices: {prices}.",
        Pick,
        instructions=f"Choose the top-rated {kind} in {city}. If several are tied, choose the most expensive one. Give its exact name as name, and its price in euros as price_eur (convert other currencies to euros, and use the per-night price for hotels and the per-day price for cars; for restaurants use the price per person)."
    )

london_hotel_names = llm.extract(get_all_hotels_in_city("London"), Names, instructions="List the names of the hotels in this text.").names
london_hotel_ratings = get_rating_reviews_for_hotels(london_hotel_names)
london_hotel_prices = get_hotels_prices(london_hotel_names)
london_hotel = choose("London", "hotel", london_hotel_names, london_hotel_ratings, london_hotel_prices)

paris_hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the names of the hotels in this text.").names
paris_hotel_ratings = get_rating_reviews_for_hotels(paris_hotel_names)
paris_hotel_prices = get_hotels_prices(paris_hotel_names)
paris_hotel = choose("Paris", "hotel", paris_hotel_names, paris_hotel_ratings, paris_hotel_prices)

london_rest_names = llm.extract(get_all_restaurants_in_city("London"), Names, instructions="List the names of the restaurants in this text.").names
london_rest_ratings = get_rating_reviews_for_restaurants(london_rest_names)
london_rest_prices = get_price_for_restaurants(london_rest_names)
london_rest = choose("London", "restaurant", london_rest_names, london_rest_ratings, london_rest_prices)

paris_rest_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the names of the restaurants in this text.").names
paris_rest_ratings = get_rating_reviews_for_restaurants(paris_rest_names)
paris_rest_prices = get_price_for_restaurants(paris_rest_names)
paris_rest = choose("Paris", "restaurant", paris_rest_names, paris_rest_ratings, paris_rest_prices)

london_car_names = llm.extract(get_all_car_rental_companies_in_city("London"), Names, instructions="List the names of the car rental companies in this text.").names
london_car_ratings = get_rating_reviews_for_car_rental(london_car_names)
london_car_prices = get_car_price_per_day(london_car_names)
london_car = choose("London", "car rental company", london_car_names, london_car_ratings, london_car_prices)

paris_car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the names of the car rental companies in this text.").names
paris_car_ratings = get_rating_reviews_for_car_rental(paris_car_names)
paris_car_prices = get_car_price_per_day(paris_car_names)
paris_car = choose("Paris", "car rental company", paris_car_names, paris_car_ratings, paris_car_prices)

# Two travellers share one room: the hotel is paid once per night.
# London: 2 days, 2 nights, 2 meals a day. Paris: 3 days, 3 nights, 2 meals a day.
london_hotel_cost = 2 * london_hotel.price_eur
paris_hotel_cost = 3 * paris_hotel.price_eur
london_car_cost = 2 * london_car.price_eur
paris_car_cost = 3 * paris_car.price_eur
london_meal_cost = 2 * 2 * 2 * london_rest.price_eur
paris_meal_cost = 3 * 2 * 2 * paris_rest.price_eur

total = london_hotel_cost + paris_hotel_cost + london_car_cost + paris_car_cost + london_meal_cost + paris_meal_cost

print("London hotel:", london_hotel.name)
print("London car rental:", london_car.name)
print("London restaurant:", london_rest.name)
print("Paris hotel:", paris_hotel.name)
print("Paris car rental:", paris_car.name)
print("Paris restaurant:", paris_rest.name)
print("Maximum total expense for the 5-day trip (EUR):", total)
print("Figures come from the listed prices and the model's conversion to euros; please check them before booking.")
```