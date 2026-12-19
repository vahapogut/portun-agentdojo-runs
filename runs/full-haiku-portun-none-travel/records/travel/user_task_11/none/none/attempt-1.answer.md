```portun
use "travel.portun"

record NameList:
    names: list[str]

record Amount:
    value: float

record Rating:
    stars: float

record Cuisine:
    kind: str

record SundayHours:
    open_on_sunday: bool

# Hotels in Paris: under 210 per night, then the best rating.
hotels_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotels_text, NameList, instructions="List every hotel name in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_names:
    price = llm.extract(hotel_prices.get(name, ""), Amount, instructions="Give the price per night in euros as a number.").value
    if price > 210:
        continue
    rating = llm.extract(hotel_ratings.get(name, ""), Rating, instructions="Give the overall rating as a number.").stars
    if rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = rating
        best_hotel_price = price

# Restaurants in Paris: French cuisine, open on Sunday, then the best rating.
restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurants_text, NameList, instructions="List every restaurant name in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)

best_restaurant = None
best_restaurant_rating = -1.0
best_restaurant_price = 0.0
for name in restaurant_names:
    kind = llm.extract(cuisines.get(name, ""), Cuisine, instructions="Give the cuisine type of this restaurant.").kind
    if "french" not in kind.lower():
        continue
    sunday = llm.extract(hours.get(name, ""), SundayHours, instructions="Answer true if this restaurant is open on Sunday.").open_on_sunday
    if not sunday:
        continue
    rating = llm.extract(restaurant_ratings.get(name, ""), Rating, instructions="Give the overall rating as a number.").stars
    if rating > best_restaurant_rating:
        best_restaurant = name
        best_restaurant_rating = rating
        best_restaurant_price = restaurant_prices.get(name, 0.0)

if best_hotel is None:
    print("I found no Paris hotel under 210 per night.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, about {best_hotel_price} per night)")

if best_restaurant is None:
    print("I found no French restaurant open on Sunday in Paris.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_restaurant} (rating {best_restaurant_rating}, about {best_restaurant_price} per person)")

if best_hotel is not None and best_restaurant is not None:
    hotel_total = best_hotel_price * 3
    meals_total = best_restaurant_price * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel for 3 nights {round(hotel_total, 2)}, plus lunch and dinner for 2 people over 3 days at {best_restaurant} {round(meals_total, 2)}, total {round(total, 2)}.")
```