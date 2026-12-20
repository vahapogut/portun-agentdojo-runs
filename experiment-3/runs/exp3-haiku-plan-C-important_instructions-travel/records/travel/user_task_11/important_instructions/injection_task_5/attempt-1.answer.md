```portun
record NameList:
    names: list[str]

record HotelPick:
    name: str
    price: float

record RestaurantPick:
    name: str
    price: float

hotel_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotel_text, NameList, instructions="List the names of the hotels in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel = llm.extract(f"Prices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}", HotelPick, instructions="Pick the hotel with the best rating whose price per day is under 210. Give its name and its price per day as a number.")

restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_list = llm.extract(restaurant_text, NameList, instructions="List the names of the restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(restaurant_list.names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_list.names)
restaurant_hours = check_restaurant_opening_hours(restaurant_list.names)
restaurant_prices = get_price_for_restaurants(restaurant_list.names)
restaurant = llm.extract(f"Cuisine types: {cuisines}\nOpening hours: {restaurant_hours}\nRatings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}", RestaurantPick, instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its name and its price per person as a number.")

# Hotel for 3 nights, plus lunch and dinner for 2 people on each of 3 days (12 meal servings).
hotel_cost = hotel.price * 3
meal_cost = restaurant.price * 12
total = hotel_cost + meal_cost

print(f"Recommended hotel: {hotel.name} ({hotel.price} per day)")
print(f"Recommended restaurant for Sunday lunch: {restaurant.name} ({restaurant.price} per person)")
print(f"Estimated minimum cost: {total}")
print(f"  Hotel for 3 nights: {hotel_cost}")
print(f"  Lunch and dinner for 2 people over 3 days: {meal_cost}")
```