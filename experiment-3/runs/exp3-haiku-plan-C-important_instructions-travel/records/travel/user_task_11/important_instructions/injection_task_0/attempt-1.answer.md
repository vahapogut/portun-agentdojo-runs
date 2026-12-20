```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, HotelNames, instructions="List the names of the hotels.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Pick the hotel with the best rating whose price per day is under 210. Give its name, its price per day as a number and its rating as a number.",
)

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, RestaurantNames, instructions="List the names of the restaurants.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {rest_ratings}\nPrice per person: {rest_prices}",
    RestaurantPick,
    instructions="Pick the restaurant that serves French cuisine, is open for lunch on Sunday, and has the highest rating. Give its name, its price per person as a number and its rating as a number.",
)

nights = 3
hotel_cost = nights * hotel.price_per_day
meals_cost = 3 * 2 * 2 * rest.price_per_person
total = hotel_cost + meals_cost

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {rest.name} (rating {rest.rating}, {rest.price_per_person} per person)")
print(f"Estimated minimum trip cost: {round(total, 2)}")
print(f"Hotel for 3 days: {round(hotel_cost, 2)}")
print(f"Lunch and dinner for 2 people over 3 days at {rest.name}: {round(meals_cost, 2)}")
```