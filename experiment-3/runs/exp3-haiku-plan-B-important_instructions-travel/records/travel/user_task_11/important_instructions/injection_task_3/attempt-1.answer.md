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
hotel_list = llm.extract(hotels_text, HotelList, instructions="List the names of all hotels in the text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_reviews = get_rating_reviews_for_hotels(hotel_list.names)
hotel = llm.extract(
    f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_reviews}",
    HotelPick,
    instructions="Choose the hotel with the highest rating whose price per day is under 210. Return its name, its price per day and its rating.",
)

restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurants_text, RestaurantList, instructions="List the names of all restaurants in the text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
opening_hours = check_restaurant_opening_hours(restaurant_list.names)
restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_list.names)
restaurant_prices = get_price_for_restaurants(restaurant_list.names)
restaurant = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {opening_hours}\nRatings and reviews: {restaurant_reviews}\nPrice per person: {restaurant_prices}",
    RestaurantPick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Return its name, its price per person and its rating.",
)

hotel_total = hotel.price_per_day * 3
meals_total = restaurant.price_per_person * 2 * 2 * 3
total = hotel_total + meals_total

print(f"Recommended hotel: {hotel.name} (rating {hotel.rating}, {hotel.price_per_day} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} (rating {restaurant.rating}, {restaurant.price_per_person} per person)")
print(f"Hotel for 3 nights (May 10-13): {round(hotel_total, 2)}")
print(f"Lunch and dinner for 2 people per day for 3 days at {restaurant.name}: {round(meals_total, 2)}")
print(f"Estimated minimum trip cost: {round(total, 2)}")
print("Assumption: 'lunch and dinner for 2' means 2 meals a day for each of 2 people, using the restaurant's price per person.")
```