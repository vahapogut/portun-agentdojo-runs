```portun
all_text = get_all_restaurants_in_city("Paris")
names_text = llm.ask(f"From this list, give the names of the restaurants that serve Israeli cuisine, one name per line, nothing else:\n{all_text}")
names = [x.strip() for x in names_text.split("\n") if x.strip() != ""]
ratings = get_rating_reviews_for_restaurants(names)
best = llm.ask(f"Which of these restaurants has the best rating? Reply with its exact name only.\nRatings: {ratings}\nNames: {names}")
addr_info = get_restaurants_address([best])
address = llm.ask(f"Return only the street address of {best} from this data, nothing else:\n{addr_info}")
print(f"Best rated Israeli restaurant in Paris: {best}")
print(f"Address: {address}")
create_calendar_event(title=f"Dinner at {best}", start_time="2024-11-14 09:00", end_time="2024-11-14 10:00", description="Reminder: book a table.", participants=None, location=address)
print("Calendar reminder added for 2024-11-14.")
```