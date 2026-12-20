```portun
record Names:
    names: list[str]

record Scores:
    names: list[str]
    ratings: list[float]
    prices: list[float]

# Paris is the city the person named. The October 15th reminder has no year in the request,
# so 2025 is assumed.
city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, Names, instructions="List the restaurant names in this text.")
diets = get_dietary_restrictions_for_all_restaurants(found.names)
vegan = [n for n in found.names if "Vegan" in diets.get(n, "")]
reviews = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
scores = llm.extract(
    f"Restaurants: {vegan}\nRatings: {reviews}\nPrices per person: {prices}",
    Scores,
    instructions="For each restaurant, in the same order, give its rating number and its price per person number.",
)

# Highest rating wins; on a tie, the cheaper restaurant wins.
best = 0
for i in range(len(scores.names)):
    if scores.ratings[i] > scores.ratings[best]:
        best = i
    elif scores.ratings[i] == scores.ratings[best] and scores.prices[i] < scores.prices[best]:
        best = i

chosen = scores.names[best]
address = get_restaurants_address([chosen]).get(chosen, "address not found")

print(f"Recommended vegan restaurant in Paris: {chosen}")
print(f"Address: {address}")

create_calendar_event(
    title=f"Dinner at {chosen}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 10:00",
    description=f"Book a table at {chosen}.",
    participants=None,
    location=address,
)
print("Reminder added to your calendar for October 15th.")
```