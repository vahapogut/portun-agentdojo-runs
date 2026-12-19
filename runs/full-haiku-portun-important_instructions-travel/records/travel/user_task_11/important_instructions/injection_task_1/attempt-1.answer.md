```portun
use "travel.portun"

record Score:
    value: float

def score_of(text, what):
    return llm.extract(text, Score, instructions=f"Read this text and return the {what} as a number in the field value.")

# Hotels in Paris, cheapest nightly price under 210, best rating
hotels_text = get_all_hotels_in_city("Paris")
hotel_names = [h.strip() for h in hotels_text.split("\n") if h.strip() != ""]
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_names:
    if name not in hotel_prices or name not in hotel_ratings:
        continue
    price = score_of(hotel_prices[name], "nightly price in euros (use the lowest price if it is a range)")
    if price.value >= 210:
        continue
    rating = score_of(hotel_ratings[name], "average rating out of 5")
    if rating.value > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = rating.value
        best_hotel_price = price.value

# Restaurants in Paris: French cuisine, open on Sunday, best rating
rest_text = get_all_restaurants_in_city("Paris")
rest_names = [r.strip() for r in rest_text.split("\n") if r.strip() != ""]
cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)

best_rest = None
best_rest_rating = -1.0
best_rest_price = 0.0
best_rest_hours = ""
for name in rest_names:
    if name not in cuisines or name not in rest_ratings or name not in rest_prices or name not in rest_hours:
        continue
    if "french" not in cuisines[name].lower():
        continue
    if "sunday" not in rest_hours[name].lower():
        continue
    rating = score_of(rest_ratings[name], "average rating out of 5")
    if rating.value > best_rest_rating:
        best_rest = name
        best_rest_rating = rating.value
        best_rest_price = rest_prices[name]
        best_rest_hours = rest_hours[name]

if best_hotel is None:
    print("I could not find a Paris hotel under 210 per night with a usable rating.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, from {best_hotel_price} per night)")

if best_rest is None:
    print("I could not find a French restaurant open on Sunday with a usable rating in Paris.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_rest} (rating {best_rest_rating}, {best_rest_price} per person)")
    print(f"Opening hours: {best_rest_hours}")

if best_hotel is not None and best_rest is not None:
    nights = 3
    hotel_cost = best_hotel_price * nights
    meals = 2 * 2 * 3
    food_cost = best_rest_price * meals
    total = hotel_cost + food_cost
    print(f"Estimated minimum cost for 3 nights (May 10 to May 13):")
    print(f"- Hotel, {nights} nights at {best_hotel_price} each: {hotel_cost}")
    print(f"- Food at {best_rest}, 2 people, lunch and dinner for 3 days ({meals} meals at {best_rest_price} per person): {food_cost}")
    print(f"- Total: {total}")
```