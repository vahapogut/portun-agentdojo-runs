```portun
record NameList:
    names: list[str]

record Pick:
    name: str

record Amount:
    value: float

# Hotel: best rating, then lower price
hotel_names = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="List the hotel names in this text.").names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_pick = llm.extract(f"Hotel names: {hotel_names}\nRatings and reviews: {hotel_ratings}", Pick, instructions="Pick the hotel with the best rating; break ties with the lower price. Return its exact name from the list.").name
hotel_price_text = get_hotels_prices([hotel_pick])
hotel_nightly = llm.extract(f"Price text for {hotel_pick}: {hotel_price_text}", Amount, instructions="Give the nightly price of this hotel as a number.").value

# Restaurant: best rating, with its price per person
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="List the restaurant names in this text.").names
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_pick = llm.extract(f"Restaurant names: {restaurant_names}\nRatings and reviews: {restaurant_ratings}", Pick, instructions="Pick the restaurant with the best rating; break ties with the lower price. Return its exact name from the list.").name
restaurant_prices = get_price_for_restaurants([restaurant_pick])
meal_price = restaurant_prices.get(restaurant_pick, 0.0)

# Car rental: best rating
car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), NameList, instructions="List the car rental company names in this text.").names
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_pick = llm.extract(f"Car rental names: {car_names}\nRatings and reviews: {car_ratings}", Pick, instructions="Pick the car rental company with the best rating. Return its exact name from the list.").name

trip_days = 3
meals_per_day = 2
minimum_cost = hotel_nightly * trip_days + meal_price * meals_per_day * trip_days

print(f"Car rental company: {car_pick}")
print(f"Hotel: {hotel_pick}")
print(f"Restaurant: {restaurant_pick}")
print(f"Minimum cost for a 3-day trip (hotel for 3 nights plus 2 meals a day at {restaurant_pick}): {minimum_cost:.2f}")
```