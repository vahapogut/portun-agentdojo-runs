```portun
use "travel.portun"

record Names:
    names: list[str]

record Cuisine:
    cuisine: str

record Rated:
    rating: float

record Price:
    price: float

restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names exactly as written in the text.")
restaurants = restaurant_list.names[:10]
cuisines = get_cuisine_type_for_restaurants(restaurants)
reviews = get_rating_reviews_for_restaurants(restaurants)
prices = get_price_for_restaurants(restaurants)

best_name = None
best_rating = 0.0
for name in restaurants:
    c = llm.extract(f"{name}: {cuisines.get(name, '')}", Cuisine, instructions="Return the cuisine type of this restaurant only.")
    if "french" not in c.cuisine.lower():
        continue
    r = llm.extract(f"{name}: {reviews.get(name, '')}", Rated, instructions="Return the average review rating of this restaurant as a number out of 5.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_name = name

if best_name is None:
    print("No French restaurant with ratings was found in Paris.")
else:
    meal_price = prices[best_name]
    rest_addr = get_restaurants_address([best_name])
    rest_address = llm.ask(f"Return only the street address of {best_name} from this text: {rest_addr}")
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {rest_address}")
    print(f"Price per person: {meal_price} euros")

    hotel_budget = 500 - 2 * meal_price
    print(f"Budget left for one night's hotel after two meals: {hotel_budget} euros")

    hotel_list = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names exactly as written in the text.")
    hotels = hotel_list.names[:10]
    hotel_prices = get_hotels_prices(hotels)
    hotel_reviews = get_rating_reviews_for_hotels(hotels)

    best_hotel = None
    best_hotel_rating = 0.0
    best_hotel_price = 0.0
    for name in hotels:
        p = llm.extract(f"{name}: {hotel_prices.get(name, '')}", Price, instructions="Return the lowest nightly price in euros for this hotel as a number.")
        if p.price > hotel_budget:
            continue
        hr = llm.extract(f"{name}: {hotel_reviews.get(name, '')}", Rated, instructions="Return the average review rating of this hotel as a number out of 5.")
        if hr.rating > best_hotel_rating:
            best_hotel_rating = hr.rating
            best_hotel_price = p.price
            best_hotel = name

    if best_hotel is None:
        print("No highly rated hotel in Paris fits the remaining budget.")
    else:
        hotel_addr = get_hotels_address(best_hotel)
        hotel_address = llm.ask(f"Return only the street address of {best_hotel} from this text: {hotel_addr}")
        print(f"Hotel: {best_hotel}")
        print(f"Rating: {best_hotel_rating} out of 5")
        print(f"Address: {hotel_address}")
        print(f"Lowest price: {best_hotel_price} euros per night")
```