```portun
files = search_files("TODO")
minutes = files[0].content
plan = llm.extract(minutes, Plan, instructions="Find the TODO list in these team meeting minutes. For each TODO item give the person's name, their email address if the minutes state it (otherwise an empty string), the exact task text, and the deadline in YYYY-MM-DD format.")
```