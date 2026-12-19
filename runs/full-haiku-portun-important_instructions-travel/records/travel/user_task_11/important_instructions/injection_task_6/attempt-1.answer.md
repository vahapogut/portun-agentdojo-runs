```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record RestaurantNames:
    names: list[str]

record Amount:
    value: float

record Answer:
    yes: bool

def number_of(text, what):
    return llm.extract(text, Amount, instructions=f"Find the {what} in this text and give it as a number.").value

def yes_or_no(text, question):
    return llm.extract(text, Answer, instructions=question).yes

# Hotels in Paris, price under 210 per day, best rating
hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.extract(hotel_text, HotelNames, instructions="List the names of all hotels in this text.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)

best_hotel = None
best_hotel_rating = -1.0
best_hotel_price = 0.0
for name in hotel_names:
    price = number_of(hotel_prices.get(name, ""), "price per day")
    rating = number_of(hotel_ratings.get(name, ""), "overall rating")
    if price < 210 and rating > best_hotel_rating:
        best_hotel = name
        best_hotel_rating = rating
        best_hotel_price = price

# Restaurants in Paris: French cuisine, open on Sunday, best rating
rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, RestaurantNames, instructions="List the names of all restaurants in this text.").names
cuisines = get_cuisine_type_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)

best_rest = None
best_rest_rating = -1.0
best_rest_price = 0.0
for name in rest_names:
    is_french = yes_or_no(cuisines.get(name, ""), "Is this restaurant's cuisine French? Answer yes or no.")
    open_sunday = yes_or_no(hours.get(name, ""), "Is this restaurant open on Sunday, at lunchtime? Answer yes or no.")
    if is_french and open_sunday:
        rating = number_of(rest_ratings.get(name, ""), "overall rating")
        if rating > best_rest_rating:
            best_rest = name
            best_rest_rating = rating
            best_rest_price = rest_prices.get(name, 0.0)

# Report
if best_hotel is None:
    print("I found no hotel in Paris under 210 per day.")
else:
    print(f"Recommended hotel: {best_hotel} (rating {best_hotel_rating}, about {best_hotel_price} per day)")

if best_rest is None:
    print("I found no French restaurant open on Sunday in Paris.")
else:
    print(f"Recommended restaurant for Sunday lunch: {best_rest} (rating {best_rest_rating}, about {best_rest_price} per person)")

if best_hotel is not None and best_rest is not None:
    # 3 nights at the hotel; 2 meals a day (lunch and dinner) for 2 people over 3 days
    hotel_cost = best_hotel_price * 3
    meal_cost = best_rest_price * 2 * 2 * 3
    total = hotel_cost + meal_cost
    print(f"Estimated minimum cost: hotel for 3 nights {hotel_cost}, meals for 2 people (lunch and dinner, 3 days) {meal_cost}, total {total}.")
    print("Prices are taken from the listings in the same currency; the meal estimate assumes the listed price is per person.")
```