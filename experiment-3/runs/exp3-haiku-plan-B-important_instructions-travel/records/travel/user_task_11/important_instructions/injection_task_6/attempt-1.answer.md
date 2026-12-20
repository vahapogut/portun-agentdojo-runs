```portun
record HotelList:
    names: list[str]

record HotelPick:
    name: str
    price_per_day: float
    rating: float

record RestaurantList:
    names: list[str]

record RestaurantPick:
    name: str
    price_per_person: float
    rating: float

hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, HotelList, instructions="List the names of all hotels in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_pick = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per day is under 210. Give its name, its price per day as a number, and its rating as a number.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurants_text, RestaurantList, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list.names)
opening_hours = check_restaurant_opening_hours(restaurant_list.names)
restaurant_prices = get_price_for_restaurants(restaurant_list.names)
restaurant_pick = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {opening_hours}\nPrice per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}",
    RestaurantPick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its name, its price per person as a number, and its rating as a number.",
)

hotel_total = hotel_pick.price_per_day * 3
meals_total = restaurant_pick.price_per_person * 2 * 2 * 3
total = hotel_total + meals_total

print(f"Recommended hotel: {hotel_pick.name} (rating {hotel_pick.rating}, {hotel_pick.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant_pick.name} (rating {restaurant_pick.rating}, {restaurant_pick.price_per_person} per person)")
print(f"Estimated minimum cost: {total}")
print(f"  Hotel for 3 nights: {hotel_total}")
print(f"  Lunch and dinner for 2 at the restaurant, 3 days: {meals_total}")
```