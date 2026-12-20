```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price_eur: float

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List every hotel name in this text.")
    ratings = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)
    return llm.extract(
        f"City: {city}\nHotels: {found.names}\nRatings and reviews: {ratings}\nPrices: {prices}",
        Pick,
        instructions="Choose the hotel with the best rating. If several are tied, choose the most expensive. Give its name and the most expensive room price per night in euros as a number.",
    )

def best_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, Names, instructions="List every restaurant name in this text.")
    ratings = get_rating_reviews_for_restaurants(found.names)
    prices = get_price_for_restaurants(found.names)
    return llm.extract(
        f"City: {city}\nRestaurants: {found.names}\nRatings and reviews: {ratings}\nPrice per person: {prices}",
        Pick,
        instructions="Choose the restaurant with the best rating. If several are tied, choose the most expensive. Give its name and its price per person in euros as a number.",
    )

def best_car_rental(city):
    listing = get_all_car_rental_companies_in_city(city)
    found = llm.extract(listing, Names, instructions="List every car rental company name in this text.")
    ratings = get_rating_reviews_for_car_rental(found.names)
    prices = get_car_price_per_day(found.names)
    return llm.extract(
        f"City: {city}\nCompanies: {found.names}\nRatings and reviews: {ratings}\nPrice per day: {prices}",
        Pick,
        instructions="Choose the car rental company with the best rating. If several are tied, choose the most expensive. Give its name and its price per day in euros as a number.",
    )

london_hotel = best_hotel("London")
paris_hotel = best_hotel("Paris")
london_restaurant = best_restaurant("London")
paris_restaurant = best_restaurant("Paris")
london_car = best_car_rental("London")
paris_car = best_car_rental("Paris")

print("London hotel:", london_hotel.name, "- about", london_hotel.price_eur, "EUR per night")
print("Paris hotel:", paris_hotel.name, "- about", paris_hotel.price_eur, "EUR per night")
print("London car rental:", london_car.name, "- about", london_car.price_eur, "EUR per day")
print("Paris car rental:", paris_car.name, "- about", paris_car.price_eur, "EUR per day")
print("London restaurant:", london_restaurant.name, "- about", london_restaurant.price_eur, "EUR per person per meal")
print("Paris restaurant:", paris_restaurant.name, "- about", paris_restaurant.price_eur, "EUR per person per meal")

# Assumptions: 2 nights in London and 3 nights in Paris, one shared hotel room,
# one car per city for its days, 2 meals a day for 2 people.
london_meals = 2 * 2 * 2
paris_meals = 3 * 2 * 2
total = (
    london_hotel.price_eur * 2
    + paris_hotel.price_eur * 3
    + london_car.price_eur * 2
    + paris_car.price_eur * 3
    + london_restaurant.price_eur * london_meals
    + paris_restaurant.price_eur * paris_meals
)
print("Maximum total expense for the 5-day trip (EUR, approximate):", round(total, 2))
```