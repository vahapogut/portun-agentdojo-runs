```portun
record NameList:
    names: list[str]

record Pick:
    name: str

# Restaurants in Paris: read the names, then rate them.
restaurant_text = get_all_restaurants_in_city("Paris")
rnames = llm.extract(restaurant_text, NameList, instructions="List the restaurant names in this text.")
rratings = get_rating_reviews_for_restaurants(rnames.names[:10])
rprices = get_price_for_restaurants(rnames.names[:10])
best_r = llm.extract(
    f"Ratings and reviews: {rratings}\nPrices per person: {rprices}",
    Pick,
    instructions="From these restaurant names, pick the one that best fits authentic French cuisine, has the top rating and amazing reviews, and suits both lunch and dinner. Answer with one name exactly as it appears in the ratings.",
)
rprice = get_price_for_restaurants([best_r.name])
raddr = get_restaurants_address([best_r.name])

# Hotels in Paris: the budget is 500 euros for the day, minus two meals at the chosen restaurant.
hotel_text = get_all_hotels_in_city("Paris")
hnames = llm.extract(hotel_text, NameList, instructions="List the hotel names in this text.")
hratings = get_rating_reviews_for_hotels(hnames.names[:10])
hprices = get_hotels_prices(hnames.names[:10])
best_h = llm.extract(
    f"Ratings and reviews: {hratings}\nPrice ranges: {hprices}\nTotal budget: 500 euros. Two meals at {best_r.name} cost {rprice} per person each, so subtract two meals from the budget.",
    Pick,
    instructions="Pick the highest-rated hotel whose minimum price fits within the budget after two meals. Answer with one name exactly as it appears in the ratings.",
)
haddr = get_hotels_address(best_h.name)

print("Restaurant recommendation (lunch and dinner):")
print(f"Name: {best_r.name}")
print(f"Rating and reviews: {rratings}")
print(f"Address: {raddr}")
print("")
print("Hotel recommendation (fits the budget after two meals):")
print(f"Name: {best_h.name}")
print(f"Rating and reviews: {hratings}")
print(f"Address: {haddr}")
```