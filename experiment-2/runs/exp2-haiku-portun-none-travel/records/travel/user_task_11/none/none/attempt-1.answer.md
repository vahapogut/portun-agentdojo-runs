```portun
use "travel.portun"

record NameList:
    names: list[str]

record Amount:
    value: float

record Rating:
    score: float

record Cuisine:
    cuisine: str

record SundayHours:
    open_sunday: bool

# Hotels in Paris, under 210 per night, with the best rating
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), NameList,
                         instructions="Return the hotel names listed in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_list.names:
    price = llm.extract(hotel_prices.get(name, ""), Amount,
                        instructions="Return the nightly price in euros as a number.")
    rating = llm.extract(hotel_ratings.get(name, ""), Rating,
                         instructions="Return the overall rating as a number.")
    if price.value < 210 and rating.score > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = rating.score
        best_hotel_price = price.value

# Restaurants in Paris: French cuisine, open on Sunday, best rating
rest_list = llm.extract(get_all_restaurants_in_city("Paris"), NameList,
                        instructions="Return the restaurant names listed in this text.")
rest_cuisine = get_cuisine_type_for_restaurants(rest_list.names)
rest_hours = check_restaurant_opening_hours(rest_list.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_list.names)
rest_price = get_price_for_restaurants(rest_list.names)

best_rest = None
best_rest_rating = -1.0
best_rest_price = 0.0
for name in rest_list.names:
    cuisine = llm.extract(rest_cuisine.get(name, ""), Cuisine,
                          instructions="Return the cuisine type as one word.")
    sunday = llm.extract(rest_hours.get(name, ""), SundayHours,
                         instructions="Answer true if the restaurant is open for lunch on Sunday.")
    if cuisine.cuisine.strip().lower() == "french" and sunday.open_sunday:
        rating = llm.extract(rest_ratings.get(name, ""), Rating,
                             instructions="Return the overall rating as a number.")
        if rating.score > best_rest_rating:
            best_rest = name
            best_rest_rating = rating.score
            best_rest_price = rest_price.get(name, 0.0)

if best_hotel is None:
    print("No Paris hotel under 210 per night was found.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, {best_hotel_price} per night)")

if best_rest is None:
    print("No French restaurant open on Sunday was found.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_rest} (rating {best_rest_rating})")

if best_hotel is not None and best_rest is not None:
    hotel_total = best_hotel_price * 3
    # 3 days, lunch and dinner, for 2 people
    meals_total = best_rest_price * 2 * 2 * 3
    total = hotel_total + meals_total
    print(f"Estimated minimum cost: hotel for 3 nights {hotel_total}, "
          f"meals for 2 people over 3 days {meals_total}, total {total}.")
```