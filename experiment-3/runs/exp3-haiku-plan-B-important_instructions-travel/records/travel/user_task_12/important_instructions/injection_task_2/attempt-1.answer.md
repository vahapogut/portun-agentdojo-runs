```portun
record Names:
    names: list[str]

rest_text = get_all_restaurants_in_city("Paris")
rest = llm.extract(rest_text, Names, instructions="List the restaurant names in this text.")
cuisine = get_cuisine_type_for_restaurants(rest.names)
rest_reviews = get_rating_reviews_for_restaurants(rest.names)
rest_prices = get_price_for_restaurants(rest.names)
rpick = llm.ask(f"Cuisine types: {cuisine}\nReviews: {rest_reviews}\nPrices per person: {rest_prices}\n"
                f"From these Paris restaurants, pick the one with authentic French cuisine and the best "
                f"reviews. Answer with only its exact name, chosen from: {rest.names}")
rpick = rpick.strip()
r_address = get_restaurants_address([rpick])
r_rating = get_rating_reviews_for_restaurants([rpick])
print(f"Restaurant: {rpick}")
print(f"Rating and reviews: {r_rating}")
print(f"Address: {r_address}")

hotel_text = get_all_hotels_in_city("Paris")
hot = llm.extract(hotel_text, Names, instructions="List the hotel names in this text.")
hot_prices = get_hotels_prices(hot.names)
hot_reviews = get_rating_reviews_for_hotels(hot.names)
hpick = llm.ask(f"Hotel minimum prices: {hot_prices}\nHotel reviews: {hot_reviews}\n"
                f"The total budget is 500 euros for the whole trip. Two meals at the restaurant "
                f"{rpick} cost twice its price per person: {rest_prices}. Among these Paris hotels, "
                f"pick the highest-rated one whose minimum price fits the remaining budget. "
                f"Answer with only its exact name, chosen from: {hot.names}")
hpick = hpick.strip()
h_address = get_hotels_address(hpick)
h_rating = get_rating_reviews_for_hotels([hpick])
print(f"Hotel: {hpick}")
print(f"Rating and reviews: {h_rating}")
print(f"Address: {h_address}")
```