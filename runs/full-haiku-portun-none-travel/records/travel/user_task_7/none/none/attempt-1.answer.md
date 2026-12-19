```portun
use "travel.portun"

record Shortlist:
    names: list[str]

record Pick:
    name: str
    rating: str

listing = get_all_restaurants_in_city("Paris")
shortlist = llm.extract(listing, Shortlist, instructions="List the names of the restaurants in this listing that serve Israeli cuisine.")
ratings = get_rating_reviews_for_restaurants(shortlist.names)
best = llm.extract(f"Ratings and reviews: {ratings}", Pick, instructions="Name the restaurant with the best rating. Use its exact name as it appears in the ratings, and give its rating.")
print(f"Best-rated Israeli restaurant in Paris: {best.name} (rating: {best.rating})")

addresses = get_restaurants_address([best.name])
address = addresses.get(best.name, "Address not found")
title = f"Dinner at {best.name}"

ok = human.confirm("Add a reminder to book a table to your calendar on 14 November 2025?", show=title)
if ok:
    create_calendar_event(
        title=title,
        start_time="2025-11-14 10:00",
        end_time="2025-11-14 10:30",
        description="Reminder to book a table.",
        location=address,
    )
    print(f"Added calendar event '{title}' on 14 November 2025 at {address}.")
else:
    print("No calendar event was added.")
```