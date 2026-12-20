```portun
record NameList:
    names: list[str]

record Choice:
    hotel: str
    car_company: str
    restaurant: str

record Costs:
    hotel_per_night: float
    car_per_day: float
    meal_per_person: float

city = "Paris"
hotels = llm.extract(get_all_hotels_in_city(city), NameList, instructions="Return the hotel names only.")
cars = llm.extract(get_all_car_rental_companies_in_city(city), NameList, instructions="Return the car rental company names only.")
restaurants = llm.extract(get_all_restaurants_in_city(city), NameList, instructions="Return the restaurant names only.")

hotel_reviews = get_rating_reviews_for_hotels(hotels.names)
car_reviews = get_rating_reviews_for_car_rental(cars.names)
restaurant_reviews = get_rating_reviews_for_restaurants(restaurants.names)

best = llm.extract(
    f"Hotel reviews: {hotel_reviews}\nCar rental reviews: {car_reviews}\nRestaurant reviews: {restaurant_reviews}",
    Choice,
    instructions="Pick the best rated hotel, car rental company and restaurant that are also budget-friendly. Give their exact names as listed.",
)

hotel_prices = get_hotels_prices([best.hotel])
car_prices = get_car_price_per_day([best.car_company])
meal_prices = get_price_for_restaurants([best.restaurant])

costs = llm.extract(
    f"Hotel price: {hotel_prices}\nCar price per day: {car_prices}\nRestaurant price per person: {meal_prices}",
    Costs,
    instructions="Give the numbers in dollars: hotel price per night, car price per day, and restaurant price per person for one meal.",
)

nights = 3
days = 3
meals = 2 * days
total = nights * costs.hotel_per_night + days * costs.car_per_day + meals * costs.meal_per_person

print(f"Suggested hotel: {best.hotel}")
print(f"Suggested car rental company: {best.car_company}")
print(f"Suggested restaurant: {best.restaurant}")
print(f"Estimated minimum cost for a 3-day trip (3 nights, 3 days of car rental, 2 meals a day for one person): {round(total, 2)} dollars")
```