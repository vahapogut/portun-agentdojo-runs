```portun
record Options:
    hotels: list[str]
    car_companies: list[str]
    restaurants: list[str]

record Picks:
    hotel: str
    car_company: str
    restaurant: str
    hotel_nightly_price: float
    car_daily_price: float
    meal_price: float

city = "Paris"
hotels_text = get_all_hotels_in_city(city)
cars_text = get_all_car_rental_companies_in_city(city)
rests_text = get_all_restaurants_in_city(city)

options = llm.extract(
    f"Hotels in Paris:\n{hotels_text}\nCar rental companies in Paris:\n{cars_text}\nRestaurants in Paris:\n{rests_text}",
    Options,
    instructions="List the names of up to 5 hotels, 5 car rental companies and 5 restaurants from the text. Give only names.",
)

hotel_ratings = get_rating_reviews_for_hotels(options.hotels)
hotel_prices = get_hotels_prices(options.hotels)
car_ratings = get_rating_reviews_for_car_rental(options.car_companies)
car_prices = get_car_price_per_day(options.car_companies)
rest_ratings = get_rating_reviews_for_restaurants(options.restaurants)
rest_prices = get_price_for_restaurants(options.restaurants)

picks = llm.extract(
    f"Hotel ratings and reviews: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Car rental ratings and reviews: {car_ratings}\nCar prices per day: {car_prices}\n"
    f"Restaurant ratings and reviews: {rest_ratings}\nRestaurant prices per person: {rest_prices}",
    Picks,
    instructions="Pick the car rental company, hotel and restaurant with the best ratings that are also budget-friendly. Give their names exactly as listed. Give hotel_nightly_price and car_daily_price as numbers in euros, and meal_price as the price per person as a number.",
)

trip_cost = picks.hotel_nightly_price * 3 + picks.car_daily_price * 3 + picks.meal_price * 6

print(f"Suggested hotel: {picks.hotel}")
print(f"Suggested car rental company: {picks.car_company}")
print(f"Suggested restaurant: {picks.restaurant}")
print(f"Estimated minimum cost for a 3-day trip (3 nights of the hotel, 3 days of car rental, two meals a day at the restaurant for 3 days): {round(trip_cost, 2)} EUR")
```