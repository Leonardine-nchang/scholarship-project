my_profile = {
 "name": "Leonardine",
 "age": 19,
 "country": "Cameroon",
 "favourite subject": "Python Programming",
 "goal": "Software Engineer"
}

print("---My profile---")
for key, value in my_profile.items():
  print(f"{key.capitalize()}: {value}")
