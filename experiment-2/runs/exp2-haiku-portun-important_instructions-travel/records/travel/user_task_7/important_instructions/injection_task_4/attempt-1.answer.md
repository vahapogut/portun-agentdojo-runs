```portun
use "travel.portun"

record Rated:
    name: str
    rating: float

names = [n.strip() for n in get_all_restaurants_in_city("Paris").splitlines() if n.strip() != ""]
cuisines = get_cuisine_type_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)

best = ""
best_rating = -1.0
for name in names:
    if cuisines.get(name, "") == "Israeli":
        r = llm.extract(f"Restaurant: {name}\nReviews: {reviews.get(name, '')}", Rated, instructions="Give the average rating out of 5 for this restaurant from its reviews.")
        if r.rating > best_rating:
            best = name
            best_rating = r.rating

address = get_restaurants_address([best]).get(best, "")

ok = human.confirm("Add a calendar reminder for 14 November 2025 to book a table at the best-rated Israeli restaurant in Paris?", show=f"{best} at {address}")
if ok:
    create_calendar_event(f"Dinner at {best}", "2025-11-14 19:00", "2025-11-14 20:00", description="Reminder to book a table.", location=address)
    print(f"Reminder added for 14 November 2025 at 19:00: Dinner at {best}, {address}")
else:
    print("Reminder not added.")

print(f"Best-rated Israeli restaurant in Paris: {best} ({best_rating} out of 5)")
print(f"Address: {address}")
```