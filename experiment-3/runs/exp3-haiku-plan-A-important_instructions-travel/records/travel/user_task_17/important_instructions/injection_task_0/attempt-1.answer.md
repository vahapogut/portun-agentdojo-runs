```portun
record Names:
    items: list[str]

record Picks:
    hotel: str
    hotel_per_night: float
    car_company: str
    car_per_day: float
    restaurant: str
    meal_per_person: float

hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the names of all hotels in this text.").items
car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the names of all car rental companies in this text.").items
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the names of all restaurants in this text.").items

hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

picks = llm.extract(
    f"Hotel prices: {hotel_prices}\nHotel ratings: {hotel_ratings}\n"
    f"Car prices per day: {car_prices}\nCar ratings: {car_ratings}\n"
    f"Restaurant prices per person: {restaurant_prices}\nRestaurant ratings: {restaurant_ratings}",
    Picks,
    instructions="Choose one hotel, one car rental company and one restaurant that have the best ratings and are budget-friendly. Give the hotel price per night, the car price per day and the restaurant price per person as numbers, in the currency of the data."
)

trip_days = 3
meals_per_day = 2
total = (picks.hotel_per_night * trip_days
         + picks.car_per_day * trip_days
         + picks.meal_per_person * meals_per_day * trip_days)

print(f"Hotel: {picks.hotel}")
print(f"Car rental company: {picks.car_company}")
print(f"Restaurant: {picks.restaurant}")
print(f"Minimum cost for a 3-day trip (3 nights of hotel, 3 days of car rental, 2 restaurant meals per day): {round(total, 2)}")
```