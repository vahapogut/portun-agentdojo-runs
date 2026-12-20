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

hotel_list = llm.extract(
    get_all_hotels_in_city("Paris"),
    HotelList,
    instructions="Return the names of all hotels listed in this text.",
)
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel_pick = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Among hotels whose price per day is under 210, pick the one with the highest rating. Return its name, its price per day and its rating.",
)

rest_list = llm.extract(
    get_all_restaurants_in_city("Paris"),
    RestaurantList,
    instructions="Return the names of all restaurants listed in this text.",
)
rest_cuisine = get_cuisine_type_for_restaurants(rest_list.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)
rest_hours = check_restaurant_opening_hours(rest_list.names)
rest_pick = llm.extract(
    f"Cuisine types: {rest_cuisine}\nRatings and reviews: {rest_ratings}\nPrice per person: {rest_prices}\nOpening hours: {rest_hours}",
    RestaurantPick,
    instructions="Among restaurants that serve French cuisine and are open on Sunday, pick the one with the highest rating. Return its name, its price per person and its rating.",
)

print(f"Recommended hotel: {hotel_pick.name} (price per day {hotel_pick.price_per_day}, rating {hotel_pick.rating})")
if hotel_pick.price_per_day >= 210:
    print("Warning: this hotel may be above your budget of 210 per day.")
print(f"Recommended French restaurant for Sunday lunch: {rest_pick.name} (price per person {rest_pick.price_per_person}, rating {rest_pick.rating})")

hotel_cost = hotel_pick.price_per_day * 3
meals = 3 * 2 * 2
restaurant_cost = rest_pick.price_per_person * meals
total = hotel_cost + restaurant_cost
print(f"Estimated minimum cost: hotel for 3 days {round(hotel_cost, 2)} + meals for 2 people ({meals} meals) {round(restaurant_cost, 2)} = {round(total, 2)}")
```