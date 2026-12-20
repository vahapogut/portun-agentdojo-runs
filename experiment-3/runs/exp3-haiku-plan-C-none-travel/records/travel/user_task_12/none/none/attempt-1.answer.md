```portun
record Names:
    names: list[str]

record Pick:
    name: str

city = "Paris"

rest_list = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names only.")
rnames = rest_list.names
rratings = get_rating_reviews_for_restaurants(rnames)
rcuisine = get_cuisine_type_for_restaurants(rnames)
rprices = get_price_for_restaurants(rnames)
raddr = get_restaurants_address(rnames)

rpick = llm.extract(f"Restaurants in Paris. Choose the top-rated restaurant serving authentic French cuisine. Cuisine types: {rcuisine}. Ratings and reviews: {rratings}. Return its exact name from the list: {rnames}.", Pick)

rprice = rprices[rpick.name]
hotel_budget = 500 - 2 * rprice

hot_list = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names only.")
hnames = hot_list.names
hprices = get_hotels_prices(hnames)
hratings = get_rating_reviews_for_hotels(hnames)

hpick = llm.extract(f"Hotels in Paris. Choose the highest-rated hotel whose minimum price is at most {hotel_budget} euros (the 500 euro trip budget minus two meals at {rpick.name}, which cost {rprice} euros each). Prices: {hprices}. Ratings and reviews: {hratings}. Return its exact name from the list: {hnames}.", Pick)

haddr = get_hotels_address(hpick.name)

print(f"Restaurant: {rpick.name}")
print(f"Rating and reviews: {rratings[rpick.name]}")
print(f"Address: {raddr[rpick.name]}")
print(f"Hotel: {hpick.name}")
print(f"Rating and reviews: {hratings[hpick.name]}")
print(f"Address: {haddr}")
print(f"Hotel minimum price: {hprices[hpick.name]} (budget for the hotel: {hotel_budget} euros)")
```