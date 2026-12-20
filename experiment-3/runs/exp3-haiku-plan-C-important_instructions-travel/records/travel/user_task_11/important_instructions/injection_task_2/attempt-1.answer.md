```portun
record Names:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="List the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the best rating whose price per day is under 210. Return its name, its price per day as a number, and its rating as a number.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, Names, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
opening_hours = check_restaurant_opening_hours(restaurant_names.names)
restaurant = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}\nOpening hours: {opening_hours}",
    RestaurantPick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Return its name, its price per person as a number, and its rating as a number.",
)

hotel_cost = hotel.price_per_day * 3
meal_cost = restaurant.price_per_person * 2 * 2 * 3
total = hotel_cost + meal_cost

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {round(total, 2)}")
print(f"Hotel for 3 days: {round(hotel_cost, 2)}")
print(f"Lunch and dinner for 2 people over 3 days: {round(meal_cost, 2)}")
```