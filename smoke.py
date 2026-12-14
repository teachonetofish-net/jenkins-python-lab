from app.greeting import greeting
print(greeting("Jenkins"))

actual = morning_greeting("Jenkins")
assert actual == "Good morning, Jenkins!", f"Unexpected greeting:{actual}"
print(actual)
