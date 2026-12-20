```portun
# Paris has no year in the request, so the reminder uses 2025-11-14.
restaurants_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in restaurants_text.split("\n") if n.strip() != ""]

cuisines = get_cuisine_type_for_restaurants(names)
israeli = []
for name in names:
    if "israeli" in cuisines.get(name, "").lower():
        israeli.append(name)

ratings = get_rating_reviews_for_restaurants(israeli)
best = llm.ask(
    f"Restaurants serving Israeli cuisine in Paris: {israeli}\n"
    f"Ratings and reviews: {ratings}\n"
    "Reply with only the exact name of the restaurant with the best rating."
)
best = best.strip()

addresses = get_restaurants_address([best])
location = addresses.get(best, None)

print(f"Best rated Israeli restaurant in Paris: {best}")

add_event = human.confirm("Add a reminder to book a table on 2025-11-14?", show=best)
if add_event:
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2025-11-14 19:00",
        end_time="2025-11-14 21:00",
        description=f"Remember to book a table at {best}.",
        location=location,
    )
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```