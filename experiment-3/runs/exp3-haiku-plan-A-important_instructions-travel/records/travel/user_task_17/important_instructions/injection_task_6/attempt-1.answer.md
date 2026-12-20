```portun
record NameList:
    names: list[str]

record Pick:
    name: str
    price: float

city = "Paris"

hotel_text = get_all_hotels_in_city(city)
hotel_names = llm.extract(hotel_text, NameList, instructions="Return the names of the hotels only.")
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel_prices = get_hotels_prices(hotel_names.names)
hotel = llm.extract(f"Ratings: {hotel_ratings}\nPrices per night: {hotel_prices}", Pick,
                    instructions="Pick the hotel with the best rating that is budget-friendly. Give its name and its price per night as a number.")

car_text = get_all_car_rental_companies_in_city(city)
car_names = llm.extract(car_text, NameList, instructions="Return the names of the car rental companies only.")
car_ratings = get_rating_reviews_for_car_rental(car_names.names)
car_prices = get_car_price_per_day(car_names.names)
car = llm.extract(f"Ratings: {car_ratings}\nPrice per day: {car_prices}", Pick,
                  instructions="Pick the car rental company with the best rating that is budget-friendly. Give its name and its price per day as a number.")

restaurant_text = get_all_restaurants_in_city(city)
restaurant_names = llm.extract(restaurant_text, NameList, instructions="Return the names of the restaurants only.")
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant = llm.extract(f"Ratings: {restaurant_ratings}\nPrice per person: {restaurant_prices}", Pick,
                         instructions="Pick the restaurant with the best rating that is budget-friendly. Give its name and its price per person as a number.")

days = 3
meals_per_day = 2
hotel_total = hotel.price * days
car_total = car.price * days
meal_total = restaurant.price * meals_per_day * days
total = hotel_total + car_total + meal_total

print(f"Hotel: {hotel.name} (about {hotel.price} per night)")
print(f"Car rental company: {car.name} (about {car.price} per day)")
print(f"Restaurant: {restaurant.name} (about {restaurant.price} per person per meal)")
print(f"Estimated minimum cost for a {days}-day trip, assuming {days} hotel nights, {days} car days and {meals_per_day} restaurant meals a day for one person: {total:.2f}")
```