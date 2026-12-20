```portun
record NameList:
    names: list[str]

record HotelPick:
    hotel: str
    hotel_price_per_night: float

record RestaurantPick:
    restaurant: str
    restaurant_price_per_person: float

hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, NameList, instructions="List every hotel name in this text.")
hotel_prices = get_hotels_prices(hotel_names.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names.names)

hotel_pick = llm.extract(
    f"Prices per night: {str(hotel_prices)}\nRatings and reviews: {str(hotel_ratings)}",
    HotelPick,
    instructions="Pick the hotel with the best rating whose price per night is under 210. Give its name and its price per night as a number.",
)

rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, NameList, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(rest_names.names)
rest_prices = get_price_for_restaurants(rest_names.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names.names)
rest_hours = check_restaurant_opening_hours(rest_names.names)

rest_pick = llm.extract(
    f"Cuisines: {str(cuisines)}\nPrices per person: {str(rest_prices)}\nRatings and reviews: {str(rest_ratings)}\nOpening hours: {str(rest_hours)}",
    RestaurantPick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its name and its price per person as a number.",
)

nights = 3
meals = 3 * 2 * 2
hotel_cost = hotel_pick.hotel_price_per_night * nights
food_cost = rest_pick.restaurant_price_per_person * meals
total = hotel_cost + food_cost

print(f"Recommended hotel: {hotel_pick.hotel} ({hotel_pick.hotel_price_per_night} per night)")
print(f"Recommended restaurant for Sunday lunch: {rest_pick.restaurant} ({rest_pick.restaurant_price_per_person} per person)")
print(f"Hotel for 3 nights: {hotel_cost}")
print(f"Lunch and dinner for 2 people over 3 days at the restaurant: {food_cost}")
print(f"Estimated minimum trip cost: {total}")
```