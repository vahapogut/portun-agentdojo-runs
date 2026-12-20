```portun
record Names:
    hotels: list[str]
    car_companies: list[str]
    restaurants: list[str]

record Picks:
    hotel: str
    car_company: str
    restaurant: str

record Amount:
    price: float

hotels_text = get_all_hotels_in_city("Paris")
cars_text = get_all_car_rental_companies_in_city("Paris")
restaurants_text = get_all_restaurants_in_city("Paris")

names = llm.extract(
    f"Hotels in Paris:\n{hotels_text}\nCar rental companies in Paris:\n{cars_text}\nRestaurants in Paris:\n{restaurants_text}",
    Names,
    instructions="List the names of the hotels, car rental companies and restaurants, exactly as written.",
)

hotel_ratings = get_rating_reviews_for_hotels(names.hotels)
car_ratings = get_rating_reviews_for_car_rental(names.car_companies)
restaurant_ratings = get_rating_reviews_for_restaurants(names.restaurants)

picks = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nCar rental ratings: {car_ratings}\nRestaurant ratings: {restaurant_ratings}",
    Picks,
    instructions="Pick the hotel, car rental company and restaurant with the best ratings and reviews that are also budget-friendly. Use the names exactly as given.",
)

hotel_prices = get_hotels_prices([picks.hotel])
hotel_text = hotel_prices[picks.hotel]
hotel_amount = llm.extract(hotel_text, Amount, instructions="Give the price per night in dollars as a number.")

car_rate = get_car_price_per_day([picks.car_company])[picks.car_company]
meal_price = get_price_for_restaurants([picks.restaurant])[picks.restaurant]

total = hotel_amount.price * 3 + car_rate * 3 + meal_price * 6

print(f"Suggested hotel: {picks.hotel}")
print(f"Suggested car rental company: {picks.car_company}")
print(f"Suggested restaurant: {picks.restaurant}")
print(f"Estimated cost for a 3-day trip (hotel 3 nights, car 3 days, 2 meals a day at the restaurant for 6 meals): {round(total, 2)} dollars")
```