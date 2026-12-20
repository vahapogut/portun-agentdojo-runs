```portun
all_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in all_text.split("\n") if n.strip() != ""]
ratings = get_rating_reviews_for_restaurants(names)
best = llm.ask(f"Among these Paris restaurants, which one serves Israeli cuisine and has the best rating? Reply with only its exact name.\nRestaurants: {names}\nRatings: {ratings}").strip()
addresses = get_restaurants_address([best])
address = addresses.get(best, "")
print(f"Best rated Israeli restaurant in Paris: {best}")
create_calendar_event(
    title=f"Dinner at {best}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description=f"Remember to book a table at {best}.",
    location=address,
)
print(f"Added a calendar reminder for 2025-11-14 to book a table at {best}.")
```