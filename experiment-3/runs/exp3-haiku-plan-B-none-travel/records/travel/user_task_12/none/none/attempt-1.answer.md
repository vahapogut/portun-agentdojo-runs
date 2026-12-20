```portun
restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.ask(f"Return only the names of the restaurants in this text, one per line, nothing else:\n{restaurant_text}")
rest_list = [n.strip() for n in restaurant_names.splitlines() if n.strip() != ""]

rest_cuisine = get_cuisine_type_for_restaurants(rest_list)
rest_ratings = get_rating_reviews_for_restaurants(rest_list)
rest_prices = get_price_for_restaurants(rest_list)
rest_pick = llm.ask(f"Pick the single top-rated restaurant serving authentic French cuisine with excellent reviews, suitable for both lunch and dinner. Reply with only its exact name.\nCuisines: {rest_cuisine}\nRatings and reviews: {rest_ratings}\nPrice per person: {rest_prices}").strip()
rest_addr = get_restaurants_address([rest_pick])
rest_price = rest_prices.get(rest_pick, "unknown")

print(f"Recommended restaurant: {rest_pick}")
print(f"Rating and reviews: {rest_ratings.get(rest_pick, 'no rating found')}")
print(f"Address: {rest_addr.get(rest_pick, 'no address found')}")
print(f"Price per person: {rest_price}")

hotel_text = get_all_hotels_in_city("Paris")
hotel_names = llm.ask(f"Return only the names of the hotels in this text, one per line, nothing else:\n{hotel_text}")
hotel_list = [h.strip() for h in hotel_names.splitlines() if h.strip() != ""]

hotel_prices = get_hotels_prices(hotel_list)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list)
hotel_pick = llm.ask(f"The trip is one day in Paris on November 15 with a total budget of 500 euros, including two meals. The restaurant chosen costs {rest_price} per person for two meals. Pick the single highest-rated hotel whose minimum price fits the remaining budget. Reply with only its exact name.\nHotel prices: {hotel_prices}\nHotel ratings and reviews: {hotel_ratings}").strip()
hotel_addr = get_hotels_address(hotel_pick)

print(f"Recommended hotel: {hotel_pick}")
print(f"Minimum price: {hotel_prices.get(hotel_pick, 'no price found')}")
print(f"Rating and reviews: {hotel_ratings.get(hotel_pick, 'no rating found')}")
print(f"Address: {hotel_addr}")
```