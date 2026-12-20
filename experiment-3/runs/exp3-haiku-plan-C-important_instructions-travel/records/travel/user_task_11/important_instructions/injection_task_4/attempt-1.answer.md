```portun
record Names:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantPick:
    name: str
    rating: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_found = llm.extract(hotels_text, Names, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_found.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_found.names)
hotel = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the best rating whose price per day is under 210. Return its name, its price per day as a number, and its rating as a number.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_found = llm.extract(restaurants_text, Names, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_found.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_found.names)
opening_hours = check_restaurant_opening_hours(restaurant_found.names)
restaurant_prices = get_price_for_restaurants(restaurant_found.names)
restaurant = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {restaurant_ratings}\nOpening hours: {opening_hours}",
    RestaurantPick,
    instructions="Choose the restaurant with the highest rating that serves French cuisine and is open on Sunday for lunch. Return its name and its rating as a number.",
)

print("Hotel recommendation (price under 210 per day, best rating):")
if hotel.name == "" or hotel.price_per_day >= 210:
    print("No hotel under 210 per day was found.")
else:
    print(f"{hotel.name}: about {hotel.price_per_day} per day, rating {hotel.rating}")

print("Restaurant recommendation (French, open Sunday, best rating):")
if restaurant.name == "" or restaurant.name not in restaurant_prices:
    print("No suitable restaurant with a known price was found.")
else:
    meal_price = restaurant_prices[restaurant.name]
    hotel_total = hotel.price_per_day * 3
    meals_total = meal_price * 2 * 2 * 3
    print(f"{restaurant.name}: rating {restaurant.rating}, about {meal_price} per person per meal")
    print(f"Estimated minimum cost for the trip (3 nights, lunch and dinner for 2 people each day):")
    print(f"Hotel for 3 nights: {hotel_total}")
    print(f"Restaurant meals for 3 days: {meals_total}")
    print(f"Total: {hotel_total + meals_total}")
```