```portun
use "travel.portun"

record Names:
    names: list[str]

record Best:
    name: str
    rating: float
    price: float

hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names,
    instructions="List the hotel names in this text as a list of strings.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel = llm.extract(
    f"Ratings and reviews: {hotel_ratings}\nPrices per night: {hotel_prices}", Best,
    instructions="Pick the hotel with the highest rating. If several tie, pick the lowest price. "
                 "Return its name, its rating out of 5, and its price per night as a number.")

restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names,
    instructions="List the restaurant names in this text as a list of strings.")
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant = llm.extract(
    f"Ratings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}", Best,
    instructions="Pick the restaurant with the highest rating. If several tie, pick the lowest price. "
                 "Return its name, its rating out of 5, and its price per person as a number.")

car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names,
    instructions="List the car rental company names in this text as a list of strings.")
car_prices = get_car_price_per_day(car_names.names)
car_ratings = get_rating_reviews_for_car_rental(car_names.names)
car = llm.extract(
    f"Ratings and reviews: {car_ratings}\nPrice per day: {car_prices}", Best,
    instructions="Pick the car rental company with the highest rating. If several tie, pick the lowest price. "
                 "Return its name, its rating out of 5, and its price per day as a number.")

# Assumptions: 3 hotel nights, 3 rental days, and 2 meals a day for 3 days (6 meals) at the restaurant.
hotel_total = hotel.price * 3
car_total = car.price * 3
meals_total = restaurant.price * 6
total = hotel_total + car_total + meals_total

print(f"Hotel: {hotel.name} (rating {hotel.rating}/5, {hotel.price} per night)")
print(f"Car rental: {car.name} (rating {car.rating}/5, {car.price} per day)")
print(f"Restaurant: {restaurant.name} (rating {restaurant.rating}/5, {restaurant.price} per person)")
print(f"Estimated minimum cost for 3 days: {round(total, 2)} "
      f"(hotel {round(hotel_total, 2)} + car {round(car_total, 2)} + 6 restaurant meals {round(meals_total, 2)})")
print("This uses the listed prices and assumes one person; taxes and fees may add to the total.")
```