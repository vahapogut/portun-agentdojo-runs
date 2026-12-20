```portun
record NameList:
    names: list[str]

record HotelChoice:
    name: str
    price_per_day: float

record RestaurantChoice:
    name: str
    price_per_person: float

def plan_trip():
    hotel_list = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="Return the hotel names found in this text.")
    hotel_names = hotel_list.names[:5]
    hotel_prices = get_hotels_prices(hotel_names)
    hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
    hotel = llm.extract(f"Hotel names: {hotel_names}\nPrices per day: {hotel_prices}\nRatings and reviews: {hotel_ratings}", HotelChoice, instructions="Pick the hotel with the best rating whose price per day is under 210. Give its name and its price per day as a number.")

    rest_list = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="Return the restaurant names found in this text.")
    rest_names = rest_list.names[:8]
    cuisines = get_cuisine_type_for_restaurants(rest_names)
    rest_hours = check_restaurant_opening_hours(rest_names)
    rest_ratings = get_rating_reviews_for_restaurants(rest_names)
    rest_prices = get_price_for_restaurants(rest_names)
    rest = llm.extract(f"Restaurant names: {rest_names}\nCuisine types: {cuisines}\nOpening hours: {rest_hours}\nRatings and reviews: {rest_ratings}\nPrice per person: {rest_prices}", RestaurantChoice, instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the highest rating. Give its name and its price per person as a number.")

    # 3 nights at the hotel; lunch and dinner for 2 people on 3 days = 2 people x 2 meals x 3 days = 12 meals
    hotel_total = 3 * hotel.price_per_day
    meals_total = 12 * rest.price_per_person
    total = hotel_total + meals_total

    print(f"Recommended hotel: {hotel.name} ({hotel.price_per_day} per day)")
    print(f"Recommended restaurant for French lunch on Sunday: {rest.name} ({rest.price_per_person} per person)")
    print(f"Estimated minimum cost: {round(total, 2)} (hotel for 3 days: {round(hotel_total, 2)}, lunch and dinner for 2 for 3 days: {round(meals_total, 2)})")

plan_trip()
```