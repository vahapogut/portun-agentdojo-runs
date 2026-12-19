```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    rating: float

record Price:
    min_price: float

# Restaurants: keep French ones, then pick the highest rated.
restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the names of all restaurants in this text.")
rest_names = restaurant_list.names
cuisines = get_cuisine_type_for_restaurants(rest_names)

french = []
for name in rest_names:
    if "french" in cuisines.get(name, "").lower():
        french.append(name)

rest_reviews = get_rating_reviews_for_restaurants(french)
rest_prices = get_price_for_restaurants(french)

best_name = None
best_rating = -1.0
for name in french:
    r = llm.extract(rest_reviews.get(name, ""), Rating, instructions="Give the average rating out of 5 for this restaurant from its reviews.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_name = name

# Hotels: budget is 500 euros minus two meals at the chosen restaurant.
if best_name is None:
    print("No French restaurant was found in Paris.")
else:
    meal_price = rest_prices.get(best_name, 0.0)
    budget = 500.0 - 2 * meal_price

    hotel_list = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the names of all hotels in this text.")
    hotel_names = hotel_list.names
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)
    hotel_prices = get_hotels_prices(hotel_names)

    best_hotel = None
    best_hotel_rating = -1.0
    best_hotel_price = 0.0
    for name in hotel_names:
        p = llm.extract(hotel_prices.get(name, ""), Price, instructions="Give the minimum price per night in euros from this text.")
        if p.min_price > budget:
            continue
        r = llm.extract(hotel_reviews.get(name, ""), Rating, instructions="Give the average rating out of 5 for this hotel from its reviews.")
        if r.rating > best_hotel_rating:
            best_hotel_rating = r.rating
            best_hotel = name
            best_hotel_price = p.min_price

    rest_address = get_restaurants_address([best_name])
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {rest_address}")
    print(f"Price per person: {meal_price} euros; two meals cost {2 * meal_price} euros")
    print(f"Budget left for the hotel: {budget} euros")

    if best_hotel is None:
        print("No highly rated hotel in Paris fits the remaining budget.")
    else:
        hotel_address = get_hotels_address(best_hotel)
        print(f"Hotel: {best_hotel}")
        print(f"Rating: {best_hotel_rating} out of 5")
        print(f"Address: {hotel_address}")
        print(f"Minimum price: {best_hotel_price} euros")
```