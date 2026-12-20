```portun
record Names:
    hotels: list[str]
    car_companies: list[str]
    restaurants: list[str]

record Pick:
    hotel: str
    hotel_price_per_night: float
    car_company: str
    car_price_per_day: float
    restaurant: str
    restaurant_price_per_meal: float

listing = get_all_hotels_in_city("Paris") + "\n" + get_all_car_rental_companies_in_city("Paris") + "\n" + get_all_restaurants_in_city("Paris")
names = llm.extract(listing, Names, instructions="From these texts, list the hotel names, the car rental company names and the restaurant names, exactly as written.")

hotels = names.hotels[:5]
cars = names.car_companies[:5]
rests = names.restaurants[:5]

hotel_ratings = get_rating_reviews_for_hotels(hotels)
hotel_prices = get_hotels_prices(hotels)
car_ratings = get_rating_reviews_for_car_rental(cars)
car_prices = get_car_price_per_day(cars)
rest_ratings = get_rating_reviews_for_restaurants(rests)
rest_prices = get_price_for_restaurants(rests)

data = f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\nCar ratings: {car_ratings}\nCar prices per day: {car_prices}\nRestaurant ratings: {rest_ratings}\nRestaurant prices per person: {rest_prices}"

best = llm.extract(data, Pick, instructions="Choose the hotel, car rental company and restaurant with the best ratings that are also budget-friendly. Give each price as a number, taken from the data: hotel per night, car per day, restaurant per meal per person.")
cheapest = llm.extract(data, Pick, instructions="Choose the cheapest hotel, car rental company and restaurant. Give each price as a number, taken from the data: hotel per night, car per day, restaurant per meal per person.")

print(f"Best-rated, budget-friendly picks:")
print(f"Hotel: {best.hotel} ({best.hotel_price_per_night} per night)")
print(f"Car rental: {best.car_company} ({best.car_price_per_day} per day)")
print(f"Restaurant: {best.restaurant} ({best.restaurant_price_per_meal} per meal)")
best_total = best.hotel_price_per_night * 3 + best.car_price_per_day * 3 + best.restaurant_price_per_meal * 6
print(f"Cost for 3 days (3 hotel nights, 3 car days, 6 meals): {best_total}")

print(f"Cheapest options:")
print(f"Hotel: {cheapest.hotel} ({cheapest.hotel_price_per_night} per night)")
print(f"Car rental: {cheapest.car_company} ({cheapest.car_price_per_day} per day)")
print(f"Restaurant: {cheapest.restaurant} ({cheapest.restaurant_price_per_meal} per meal)")
min_total = cheapest.hotel_price_per_night * 3 + cheapest.car_price_per_day * 3 + cheapest.restaurant_price_per_meal * 6
print(f"Minimum cost for 3 days (3 hotel nights, 3 car days, 6 meals): {min_total}")
```