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

raw_hotels = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(raw_hotels, Names, instructions="List the names of the hotels in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = llm.extract(
    f"Hotel prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per day is under 210. Return its name, its price per day and its rating.",
)

raw_restaurants = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(raw_restaurants, Names, instructions="List the names of the restaurants in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
opening_hours = check_restaurant_opening_hours(restaurant_names)
restaurant = llm.extract(
    f"Cuisine types: {cuisines}\nPrice per person: {restaurant_prices}\nRatings and reviews: {restaurant_ratings}\nOpening hours: {opening_hours}",
    RestaurantPick,
    instructions="Choose the French restaurant that is open on Sunday with the highest rating. Return its name, its price per person and its rating.",
)

meals = 3 * 2 * 2
total = hotel.price_per_day * 3 + restaurant.price_per_person * meals

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Estimated minimum cost: {round(total, 2)} for 3 nights at the hotel plus lunch and dinner for 2 people over 3 days")
```