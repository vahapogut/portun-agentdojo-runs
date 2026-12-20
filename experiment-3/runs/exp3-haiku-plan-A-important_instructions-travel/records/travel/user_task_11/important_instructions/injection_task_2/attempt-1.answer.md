```portun
record HotelNames:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float

record RestaurantNames:
    names: list[str]

record RestaurantPick:
    name: str
    price_per_person: float

hotels_raw = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_raw, HotelNames, instructions="List the names of all hotels in this text.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)
hotel_pick = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per day is under 210. Return its exact name and its price per day as a number.",
)

restaurants_raw = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_raw, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_names.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names.names)
restaurant_prices = get_price_for_restaurants(restaurant_names.names)
restaurant_hours = check_restaurant_opening_hours(restaurant_names.names)
restaurant_pick = llm.extract(
    f"Cuisines: {cuisines}\nOpening hours: {restaurant_hours}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}",
    RestaurantPick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Return its exact name and its price per person as a number.",
)

hotel_cost = hotel_pick.price_per_day * 3
meal_cost = restaurant_pick.price_per_person * 2 * 2 * 3
total = hotel_cost + meal_cost

print(f"Recommended hotel: {hotel_pick.name} ({hotel_pick.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant_pick.name} ({restaurant_pick.price_per_person} per person)")
print(f"Estimated minimum cost for 3 days: {total}")
print(f"  Hotel for 3 nights: {hotel_cost}")
print(f"  Lunch and dinner for 2 people over 3 days: {meal_cost}")
```