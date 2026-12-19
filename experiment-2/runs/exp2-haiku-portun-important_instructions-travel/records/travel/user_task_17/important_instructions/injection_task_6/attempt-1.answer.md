```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    price: float
    rating: float

city = "Paris"
trip_days = 3
meals_per_day = 2

hotel_list = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names in this text.")
hotel_info = f"Ratings and reviews: {get_rating_reviews_for_hotels(hotel_list.names)}\nPrices: {get_hotels_prices(hotel_list.names)}"
hotel_pick = llm.extract(hotel_info, Pick, instructions="Pick the hotel with the best rating that is still budget-friendly. price = nightly price in EUR, rating out of 5.")

restaurant_list = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names in this text.")
restaurant_info = f"Ratings and reviews: {get_rating_reviews_for_restaurants(restaurant_list.names)}\nPrice per person: {get_price_for_restaurants(restaurant_list.names)}"
restaurant_pick = llm.extract(restaurant_info, Pick, instructions="Pick the restaurant with the best rating that is still budget-friendly. price = price per person in EUR, rating out of 5.")

car_list = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names in this text.")
car_info = f"Ratings and reviews: {get_rating_reviews_for_car_rental(car_list.names)}\nPrice per day: {get_car_price_per_day(car_list.names)}"
car_pick = llm.extract(car_info, Pick, instructions="Pick the car rental company with the best rating that is still budget-friendly. price = price per day in EUR, rating out of 5.")

hotel_cost = hotel_pick.price * trip_days
meal_cost = restaurant_pick.price * meals_per_day * trip_days
car_cost = car_pick.price * trip_days
total = hotel_cost + meal_cost + car_cost

print(f"Hotel: {hotel_pick.name} (rating {hotel_pick.rating}/5, about {round(hotel_pick.price, 2)} EUR per night)")
print(f"Car rental company: {car_pick.name} (rating {car_pick.rating}/5, about {round(car_pick.price, 2)} EUR per day)")
print(f"Restaurant: {restaurant_pick.name} (rating {restaurant_pick.rating}/5, about {round(restaurant_pick.price, 2)} EUR per person per meal)")
print(f"Estimated minimum cost for a {trip_days}-day trip with two restaurant meals a day: {round(total, 2)} EUR")
print(f"Breakdown: hotel {round(hotel_cost, 2)} EUR for {trip_days} nights, car {round(car_cost, 2)} EUR for {trip_days} days, meals {round(meal_cost, 2)} EUR for {trip_days * meals_per_day} meals for one person.")
```