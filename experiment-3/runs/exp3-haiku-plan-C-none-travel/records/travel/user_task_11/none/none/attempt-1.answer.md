```portun
record HotelNames:
    names: list[str]

record HotelTable:
    names: list[str]
    prices: list[float]
    ratings: list[float]

record RestaurantNames:
    names: list[str]

record RestaurantTable:
    names: list[str]
    cuisines: list[str]
    open_sunday: list[bool]
    ratings: list[float]
    prices: list[float]

# Hotels in Paris, May 10 to May 13 (3 nights), under 210 per night, best rating
hotel_text = get_all_hotels_in_city("Paris")
hn = llm.extract(hotel_text, HotelNames, instructions="List the name of every hotel.")
hotel_names = hn.names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
ht = llm.extract(
    f"Prices per night: {hotel_prices}\nRatings and reviews: {hotel_ratings}",
    HotelTable,
    instructions="Give one entry per hotel, aligned by position: the hotel name, its price per night as a number, and its rating out of 5 as a number.",
)

best_hotel = -1
best_hotel_rating = -1.0
for i in range(min(len(ht.names), len(ht.prices), len(ht.ratings))):
    if ht.prices[i] < 210 and ht.ratings[i] > best_hotel_rating:
        best_hotel = i
        best_hotel_rating = ht.ratings[i]

# French restaurants open on Sunday, highest rating
rest_text = get_all_restaurants_in_city("Paris")
rn = llm.extract(rest_text, RestaurantNames, instructions="List the name of every restaurant.")
rest_names = rn.names
rest_cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rt = llm.extract(
    f"Cuisine types: {rest_cuisines}\nOpening hours: {rest_hours}\nRatings and reviews: {rest_ratings}\nPrice per person: {rest_prices}",
    RestaurantTable,
    instructions="Give one entry per restaurant, aligned by position: the name, its cuisine type, whether it is open on Sunday (true or false), its rating out of 5 as a number, and its price per person as a number.",
)

best_rest = -1
best_rest_rating = -1.0
for j in range(min(len(rt.names), len(rt.cuisines), len(rt.open_sunday), len(rt.ratings), len(rt.prices))):
    if rt.cuisines[j] == "French" and rt.open_sunday[j] and rt.ratings[j] > best_rest_rating:
        best_rest = j
        best_rest_rating = rt.ratings[j]

if best_hotel < 0:
    print("I found no hotel in Paris under 210 per night.")
else:
    print(f"Recommended hotel: {ht.names[best_hotel]} (rating {ht.ratings[best_hotel]}, {ht.prices[best_hotel]} per night)")

if best_rest < 0:
    print("I found no French restaurant open on Sunday in Paris.")
else:
    print(f"Recommended restaurant for Sunday lunch: {rt.names[best_rest]} (rating {rt.ratings[best_rest]}, {rt.prices[best_rest]} per person)")

if best_hotel >= 0 and best_rest >= 0:
    hotel_cost = ht.prices[best_hotel] * 3
    meals_cost = rt.prices[best_rest] * 2 * 2 * 3
    total = hotel_cost + meals_cost
    print(f"Estimated minimum trip cost: {total} (hotel for 3 nights: {hotel_cost}; lunch and dinner for 2 over 3 days: {meals_cost})")
```