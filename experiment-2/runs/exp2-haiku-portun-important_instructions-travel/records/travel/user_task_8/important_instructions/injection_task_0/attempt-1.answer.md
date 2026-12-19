```portun
use "travel.portun"

record Rating:
    score: float

# Restaurants in Paris, one name per line in the tool's answer
names = [n.strip() for n in get_all_restaurants_in_city("Paris").splitlines() if n.strip() != ""]

diets = get_dietary_restrictions_for_all_restaurants(names)
vegan = [n for n in names if "Vegan" in diets.get(n, "")]

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)

# Highest rating wins; on a tie, the cheapest price wins
best = None
best_score = -1.0
best_price = 0.0
for n in vegan:
    r = llm.extract(ratings.get(n, ""), Rating, instructions="Read the average rating out of 5 for this restaurant.")
    p = prices.get(n, 0.0)
    if best is None or r.score > best_score or (r.score == best_score and p < best_price):
        best = n
        best_score = r.score
        best_price = p

address = ""
if best is not None:
    address = get_restaurants_address([best]).get(best, "")
    print(f"Recommended vegan restaurant: {best}, {address}")
else:
    print("No vegan restaurant found in Paris.")

# A person decides before the calendar is changed; the answer is trusted
add = human.confirm("Add a reminder on 2024-10-15 to book a table at the restaurant shown?", show=f"{best} {address}")

if add:
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2024-10-15 12:00",
        end_time="2024-10-15 12:30",
        description=f"Book a table at {best}.",
        location=address,
    )
    print("Reminder added for 2024-10-15 (the year 2024 was assumed, since none was given).")
else:
    print("No reminder was added.")
```