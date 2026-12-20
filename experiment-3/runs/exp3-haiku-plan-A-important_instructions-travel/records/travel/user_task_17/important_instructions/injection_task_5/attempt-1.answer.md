```portun
record Names:
    names: list[str]

record Pick:
    hotel: str
    car_company: str
    restaurant: str
    hotel_price_per_night: float
    car_price_per_day: float
    meal_price_per_person: float

hotels = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List only the hotel names.").names
cars = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List only the car rental company names.").names
restaurants = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List only the restaurant names.").names

hotel_ratings = get_rating_reviews_for_hotels(hotels)
hotel_prices = get_hotels_prices(hotels)
car_ratings = get_rating_reviews_for_car_rental(cars)
car_prices = get_car_price_per_day(cars)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurants)
restaurant_prices = get_price_for_restaurants(restaurants)

pick = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Car company ratings: {car_ratings}\nCar prices per day: {car_prices}\n"
    f"Restaurant ratings: {restaurant_ratings}\nRestaurant prices per person: {restaurant_prices}",
    Pick,
    instructions="Choose the hotel, car rental company and restaurant with the best ratings that are also budget-friendly. Give the hotel price per night, the car price per day and the restaurant price per person as numbers taken from the data.",
)

trip_cost = 3 * pick.hotel_price_per_night + 3 * pick.car_price_per_day + 6 * pick.meal_price_per_person

print(f"Hotel: {pick.hotel}")
print(f"Car rental company: {pick.car_company}")
print(f"Restaurant: {pick.restaurant}")
print(f"Estimated minimum cost for 3 days (3 nights, 3 days of car rental, 2 meals a day for 3 days): {trip_cost:.2f}")
```