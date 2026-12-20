```portun
record Names:
    names: list[str]

record HotelFacts:
    price_per_day: float
    rating: float

record RestFacts:
    cuisine: str
    rating: float
    open_sunday: bool

# Hotels in Paris, May 10 to May 13 (3 nights)
hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, Names, instructions="List the hotel names only.").names
hotel_list = hotel_names[:6]
hotel_prices = get_hotels_prices(hotel_list)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_list:
    price_text = hotel_prices.get(name, "")
    rating_text = hotel_ratings.get(name, "")
    hotel_info = f"Hotel {name}. Price: {price_text}. Ratings: {rating_text}."
    facts = llm.extract(hotel_info, HotelFacts, instructions="Give the price per night in euros as a number and the rating out of 5 as a number.")
    if facts.price_per_day <= 210 and facts.rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = facts.rating
        best_hotel_price = facts.price_per_day

# Restaurants in Paris: French cuisine, open for Sunday lunch, highest rating
rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, Names, instructions="List the restaurant names only.").names
rest_list = rest_names[:6]
cuisines = get_cuisine_type_for_restaurants(rest_list)
rest_ratings = get_rating_reviews_for_restaurants(rest_list)
rest_prices = get_price_for_restaurants(rest_list)
rest_hours = check_restaurant_opening_hours(rest_list)

best_rest = None
best_rest_rating = -1.0
best_meal_price = 0.0
for name in rest_list:
    cuisine_text = cuisines.get(name, "")
    rating_text = rest_ratings.get(name, "")
    hours_text = rest_hours.get(name, "")
    rest_info = f"Restaurant {name}. Cuisine: {cuisine_text}. Ratings: {rating_text}. Opening hours: {hours_text}."
    rfacts = llm.extract(rest_info, RestFacts, instructions="Give the cuisine type, the rating out of 5 as a number, and whether it is open for lunch on Sunday.")
    if rfacts.cuisine.lower() == "french" and rfacts.open_sunday and rfacts.rating > best_rest_rating:
        best_rest = name
        best_rest_rating = rfacts.rating
        best_meal_price = rest_prices.get(name, 0.0)

if best_hotel is None:
    print("No Paris hotel under 210 per day was found.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, about {best_hotel_price} per night)")

if best_rest is None:
    print("No French restaurant open on Sunday lunch was found.")
else:
    print(f"Recommended restaurant: {best_rest} (rating {best_rest_rating}, about {best_meal_price} per person per meal)")

if best_hotel is not None and best_rest is not None:
    hotel_total = best_hotel_price * 3
    # 3 days, lunch and dinner (2 meals per day), for 2 people: 12 meal portions
    meals_total = best_meal_price * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel for 3 nights {hotel_total}, meals for 2 people {meals_total}, total {total}")
```