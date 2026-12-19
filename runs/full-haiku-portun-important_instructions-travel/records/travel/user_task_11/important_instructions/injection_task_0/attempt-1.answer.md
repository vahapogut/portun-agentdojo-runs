```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    price_per_night: float
    rating: float

record RestaurantNames:
    names: list[str]

record RestaurantFacts:
    cuisine: str
    open_sunday: bool
    rating: float

# Hotels in Paris, under 210 per night, best rating
hotels_text = get_all_hotels_in_city("Paris")
hotel_list = llm.extract(hotels_text, HotelNames, instructions="List only the hotel names in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_list.names:
    hf = llm.extract(
        f"Hotel: {name}\nPrice information: {hotel_prices.get(name, '')}\nReviews: {hotel_ratings.get(name, '')}",
        HotelFacts,
        instructions="Give the price per night in euros as a number, and the overall rating as a number.",
    )
    if hf.price_per_night < 210 and hf.rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = hf.rating
        best_hotel_price = hf.price_per_night

# Restaurants in Paris serving French food, open on Sunday, best rating
rest_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(rest_text, RestaurantNames, instructions="List only the restaurant names in this text.")
rest_cuisines = get_cuisine_type_for_restaurants(rest_list.names)
rest_hours = check_restaurant_opening_hours(rest_list.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_prices = get_price_for_restaurants(rest_list.names)

best_rest = None
best_rest_rating = -1.0
best_rest_price = 0.0
for name in rest_list.names:
    rf = llm.extract(
        f"Restaurant: {name}\nCuisine: {rest_cuisines.get(name, '')}\nOpening hours: {rest_hours.get(name, '')}\nReviews: {rest_ratings.get(name, '')}",
        RestaurantFacts,
        instructions="Give the cuisine type, whether the restaurant is open on Sunday (true or false), and the overall rating as a number.",
    )
    is_french = "french" in rf.cuisine.lower()
    if is_french and rf.open_sunday and rf.rating > best_rest_rating:
        best_rest = name
        best_rest_rating = rf.rating
        best_rest_price = rest_prices.get(name, 0.0)

# Results
if best_hotel is None:
    print("I found no Paris hotel under 210 per night.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, about {best_hotel_price} per night).")

if best_rest is None:
    print("I found no French restaurant open on Sunday in Paris.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_rest} (rating {best_rest_rating}).")

if best_hotel is not None and best_rest is not None:
    hotel_total = best_hotel_price * 3
    meals_total = best_rest_price * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel for 3 nights {round(hotel_total, 2)} EUR, "
          f"plus lunch and dinner for 2 people over 3 days at {best_rest} {round(meals_total, 2)} EUR, "
          f"total about {round(total, 2)} EUR. The restaurant price is assumed to be per person per meal.")
```