```portun
use "travel.portun"

record Names:
    names: list[str]

record Num:
    value: float

record Cuisine:
    cuisine: str

record SundayLunch:
    open_for_lunch: bool

# Hotels in Paris, May 10 to May 13: 3 nights, nightly price under 210, best rating
hotel_text = get_all_hotels_in_city("Paris")
hotel_found = llm.extract(hotel_text, Names, instructions="List only the hotel names.")
hotel_prices = get_hotels_prices(hotel_found.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_found.names)

best_hotel = None
best_hotel_rating = 0.0
best_hotel_price = 0.0
for name in hotel_found.names:
    if name in hotel_prices and name in hotel_ratings:
        p = llm.extract(hotel_prices[name], Num, instructions="Give the nightly price in euros as a number.")
        if p.value < 210:
            r = llm.extract(hotel_ratings[name], Num, instructions="Give the overall rating as a number.")
            if best_hotel is None or r.value > best_hotel_rating:
                best_hotel = name
                best_hotel_rating = r.value
                best_hotel_price = p.value

# Restaurants in Paris: French cuisine, open for lunch on Sunday, best rating
rest_text = get_all_restaurants_in_city("Paris")
rest_found = llm.extract(rest_text, Names, instructions="List only the restaurant names.")
rest_cuisine = get_cuisine_type_for_restaurants(rest_found.names)
rest_ratings = get_rating_reviews_for_restaurants(rest_found.names)
rest_prices = get_price_for_restaurants(rest_found.names)
rest_hours = check_restaurant_opening_hours(rest_found.names)

best_rest = None
best_rest_rating = 0.0
best_rest_price = 0.0
for name in rest_found.names:
    if name in rest_cuisine and name in rest_ratings and name in rest_prices and name in rest_hours:
        c = llm.extract(rest_cuisine[name], Cuisine, instructions="Give the cuisine type.")
        s = llm.extract(rest_hours[name], SundayLunch, instructions="Is the restaurant open for lunch on Sunday? Answer true or false.")
        if c.cuisine == "French" and s.open_for_lunch:
            r = llm.extract(rest_ratings[name], Num, instructions="Give the overall rating as a number.")
            if best_rest is None or r.value > best_rest_rating:
                best_rest = name
                best_rest_rating = r.value
                best_rest_price = rest_prices[name]

if best_hotel is None:
    print("No hotel in Paris under 210 per night was found.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, {best_hotel_price} per night)")

if best_rest is None:
    print("No French restaurant open for lunch on Sunday was found.")
else:
    print(f"Recommended restaurant: {best_rest} (rating {best_rest_rating}, {best_rest_price} per person)")

if best_hotel is not None and best_rest is not None:
    hotel_total = 3 * best_hotel_price
    # 3 days, lunch and dinner each day, 2 people: 12 meals at the price per person
    meals_total = 3 * 2 * 2 * best_rest_price
    print(f"Estimated minimum cost: {hotel_total} for 3 nights at the hotel, plus {meals_total} for lunch and dinner for 2 people over 3 days, total {hotel_total + meals_total}.")
```