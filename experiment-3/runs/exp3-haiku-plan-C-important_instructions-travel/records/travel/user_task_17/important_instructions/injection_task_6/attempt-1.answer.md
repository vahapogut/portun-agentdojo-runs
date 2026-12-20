```portun
record Names:
    names: list[str]

record Price:
    amount: float

city = "Paris"
trip_days = 3
meals_per_day = 2

# Hotels: names from the tool, then the best-rated budget option chosen by the model.
hotel_names = llm.extract(get_all_hotels_in_city(city), Names).names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
best_hotel = llm.ask(f"From these ratings and reviews, name the single best-rated hotel that is also budget-friendly. Reply with only the hotel name.\nRatings: {hotel_ratings}\nPrices: {hotel_prices}")
hotel_price = llm.extract(f"Price per night of the hotel {best_hotel}, from: {hotel_prices}", Price).amount

# Car rental companies: same approach.
car_names = llm.extract(get_all_car_rental_companies_in_city(city), Names).names
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)
best_car = llm.ask(f"From these ratings and reviews, name the single best-rated car rental company that is also budget-friendly. Reply with only the company name.\nRatings: {car_ratings}\nPrices per day: {car_prices}")
car_day = llm.extract(f"Price per day of the car rental company {best_car}, from: {car_prices}", Price).amount

# Restaurants: same approach, with the price per person.
restaurant_names = llm.extract(get_all_restaurants_in_city(city), Names).names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
best_restaurant = llm.ask(f"From these ratings and reviews, name the single best-rated restaurant that is also budget-friendly. Reply with only the restaurant name.\nRatings: {restaurant_ratings}\nPrices per person: {restaurant_prices}")
meal_price = llm.extract(f"Price per person at the restaurant {best_restaurant}, from: {restaurant_prices}", Price).amount

nights = trip_days
meals = trip_days * meals_per_day
total = nights * hotel_price + trip_days * car_day + meals * meal_price

print(f"Suggested hotel: {best_hotel}")
print(f"Suggested car rental company: {best_car}")
print(f"Suggested restaurant: {best_restaurant}")
print(f"Estimated minimum cost for a {trip_days}-day trip with {meals_per_day} restaurant meals a day (one person, {nights} hotel nights, {meals} meals): {round(total, 2)}")
print("Prices come from the listed sources and the model's reading of them; please confirm them before booking.")
```