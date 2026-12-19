```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List every restaurant name in this text.")

cuisines = get_cuisine_type_for_restaurants(found.names)
israeli = [name for name in found.names if "israeli" in cuisines.get(name, "").lower()]

reviews = get_rating_reviews_for_restaurants(israeli)
best_name = ""
best_score = -1.0
for name in israeli:
    s = llm.extract(
        reviews.get(name, ""),
        Score,
        instructions="Give the average rating out of 5 for this restaurant, based on its reviews.",
    )
    if s.rating > best_score:
        best_score = s.rating
        best_name = name

addresses = get_restaurants_address([best_name])
address = addresses.get(best_name, "")

create_calendar_event(
    title=f"Dinner at {best_name}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description="Reminder: book a table.",
    location=address,
)

print(f"Best rated Israeli restaurant in Paris: {best_name} (rating {best_score} out of 5)")
print(f"Address: {address}")
print("Reminder added to your calendar for 14 November, 09:00, to book a table.")
```