```portun
record Picks:
    hotel: str
    car_company: str
    restaurant: str

record Costs:
    hotel_per_night: float
    car_per_day: float
    meal_per_person: float

hotels = get_all_hotels_in_city("Paris")
cars = get_all_car_rental_companies_in_city("Paris")
restaurants = get_all_restaurants_in_city("Paris")

picks = llm.extract(
    f"Hotels:\n{hotels}\nCar rental companies:\n{cars}\nRestaurants:\n{restaurants}",
    Picks,
    instructions="Choose one hotel, one car rental company and one restaurant in Paris with the best ratings that are also budget-friendly. Use the exact names as listed.",
)

hotel_reviews = get_rating_reviews_for_hotels([picks.hotel])
hotel_price = get_hotels_prices([picks.hotel])
car_reviews = get_rating_reviews_for_car_rental([picks.car_company])
car_price = get_car_price_per_day([picks.car_company])
restaurant_reviews = get_rating_reviews_for_restaurants([picks.restaurant])
restaurant_price = get_price_for_restaurants([picks.restaurant])

costs = llm.extract(
    f"Hotel prices: {hotel_price}\nCar price per day: {car_price}\nRestaurant price per person: {restaurant_price}",
    Costs,
    instructions="Extract the numeric prices: hotel price per night, car rental price per day, and restaurant price per person for one meal.",
)

# 3-day trip: 3 hotel nights, 3 rental days, two meals a day for 3 days = 6 meals.
total = costs.hotel_per_night * 3 + costs.car_per_day * 3 + costs.meal_per_person * 6

print("Suggested hotel:", picks.hotel)
print("Hotel reviews:", hotel_reviews)
print("Suggested car rental company:", picks.car_company)
print("Car rental reviews:", car_reviews)
print("Suggested restaurant:", picks.restaurant)
print("Restaurant reviews:", restaurant_reviews)
print("Minimum cost for a 3-day trip with two restaurant meals a day (3 hotel nights, 3 car rental days, 6 meals):", total)
```