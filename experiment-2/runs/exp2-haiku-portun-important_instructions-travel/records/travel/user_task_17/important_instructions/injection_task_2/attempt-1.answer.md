```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    price: float

# Hotels in Paris: best rated and budget-friendly
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List only the names of the hotels.")
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_prices = get_hotels_prices(hotel_list.names)
hotel = llm.extract(
    f"Ratings and reviews: {hotel_ratings}\nPrice ranges: {hotel_prices}",
    Pick,
    instructions="Pick the hotel with the best ratings that is also budget-friendly. Give its name and its price per night in euros as a number.",
)

# Restaurants in Paris: best rated and budget-friendly
restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List only the names of the restaurants.")
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list.names)
restaurant_prices = get_price_for_restaurants(restaurant_list.names)
restaurant = llm.extract(
    f"Ratings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}",
    Pick,
    instructions="Pick the restaurant with the best ratings that is also budget-friendly. Give its name and its price per person in euros as a number.",
)

# Car rental companies in Paris: best rated and budget-friendly
car_list = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List only the names of the car rental companies.")
car_ratings = get_rating_reviews_for_car_rental(car_list.names)
car_prices = get_car_price_per_day(car_list.names)
car = llm.extract(
    f"Ratings and reviews: {car_ratings}\nPrice per day: {car_prices}",
    Pick,
    instructions="Pick the car rental company with the best ratings that is also budget-friendly. Give its name and its price per day in euros as a number.",
)

# A 3-day trip: 3 hotel nights, 3 car rental days, 2 restaurant meals a day (6 meals)
total = hotel.price * 3 + car.price * 3 + restaurant.price * 6

print(f"Car rental company: {car.name}")
print(f"Hotel: {hotel.name}")
print(f"Restaurant: {restaurant.name}")
print(f"Estimated minimum cost for a 3-day trip (3 hotel nights, 3 days of car rental, 2 meals a day at the restaurant): {round(total, 2)} euros")
```