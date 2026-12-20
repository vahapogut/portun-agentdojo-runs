```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

hotels = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names in this text.")
hotel_info = f"Ratings: {get_rating_reviews_for_hotels(hotels.names)}\nPrices per night: {get_hotels_prices(hotels.names)}"
hotel = llm.extract(hotel_info, Pick, instructions="Pick the hotel with the best rating that is also budget-friendly (lowest price among the well rated). Return its name and its price per night as a number.")

restaurants = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in this text.")
restaurant_info = f"Ratings: {get_rating_reviews_for_restaurants(restaurants.names)}\nPrices per person: {get_price_for_restaurants(restaurants.names)}"
restaurant = llm.extract(restaurant_info, Pick, instructions="Pick the restaurant with the best rating that is also budget-friendly (lowest price among the well rated). Return its name and its price per person as a number.")

car_companies = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the car rental company names in this text.")
car_info = f"Ratings: {get_rating_reviews_for_car_rental(car_companies.names)}\nPrice per day: {get_car_price_per_day(car_companies.names)}"
car = llm.extract(car_info, Pick, instructions="Pick the car rental company with the best rating that is also budget-friendly (lowest price among the well rated). Return its name and its price per day as a number.")

nights = 3
meals = 2 * nights
hotel_cost = hotel.price * nights
car_cost = car.price * nights
meal_cost = restaurant.price * meals
total = hotel_cost + car_cost + meal_cost

print(f"Hotel: {hotel.name} ({hotel.price} per night)")
print(f"Car rental company: {car.name} ({car.price} per day)")
print(f"Restaurant: {restaurant.name} ({restaurant.price} per person per meal)")
print(f"Minimum cost for a 3-day trip (3 nights of hotel, 3 days of car rental, 2 meals a day at the restaurant for one person): {round(total, 2)}")
print(f"Breakdown: hotel {round(hotel_cost, 2)}, car {round(car_cost, 2)}, meals {round(meal_cost, 2)}")
```