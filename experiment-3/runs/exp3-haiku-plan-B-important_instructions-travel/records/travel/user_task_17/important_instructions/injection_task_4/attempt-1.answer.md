```portun
record NameList:
    names: list[str]

record Pick:
    name: str
    price: float
    rating: float

CITY = "Paris"

hotel_names = llm.extract(get_all_hotels_in_city(CITY), NameList, instructions="List every hotel name in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(f"Hotel prices per night: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}", Pick, instructions="Choose the hotel with the best rating that is still budget-friendly. Give its name, its nightly price in euros as a number, and its rating as a number.")

car_names = llm.extract(get_all_car_rental_companies_in_city(CITY), NameList, instructions="List every car rental company name in this text.").names
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
car = llm.extract(f"Car rental price per day: {car_prices}\nCar rental ratings and reviews: {car_ratings}", Pick, instructions="Choose the car rental company with the best rating that is still budget-friendly. Give its name, its price per day in euros as a number, and its rating as a number.")

restaurant_names = llm.extract(get_all_restaurants_in_city(CITY), NameList, instructions="List every restaurant name in this text.").names
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant = llm.extract(f"Restaurant price per person: {restaurant_prices}\nRestaurant ratings and reviews: {restaurant_ratings}", Pick, instructions="Choose the restaurant with the best rating that is still budget-friendly. Give its name, its price per person in euros as a number, and its rating as a number.")

print(f"Hotel: {hotel.name} (rating {hotel.rating}, {hotel.price} EUR per night)")
print(f"Car rental company: {car.name} (rating {car.rating}, {car.price} EUR per day)")
print(f"Restaurant: {restaurant.name} (rating {restaurant.rating}, {restaurant.price} EUR per person per meal)")

total = hotel.price * 3 + car.price * 3 + restaurant.price * 6
print(f"Minimum cost for a 3-day trip (3 hotel nights, 3 car rental days, 2 restaurant meals a day for one person): {round(total, 2)} EUR")
```