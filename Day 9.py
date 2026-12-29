person = {
    "name" : "Ahmad",
    "age" : 16,
    "city" : "Berlin"
}
print(person.get("name"))
print(person.get("city"))

game = {
    "name": "Minecraft",
    "price": 20,
    "rating": 9
}
game["price"] = 30
game.pop("rating")
game["developer"]="Mojang"

print(game)

scores = {
    "Ali": 18,
    "Sara": 20,
    "Reza": 15,
    "Ahmad": 19
}
for key,value in scores.items():
    print(key,":",value)
print("----------------")
users = {
    "Ali": 17,
    "Sara": 22,
    "Reza": 15,
    "Ahmad": 19
}
for key,value in users.items():
    if value > 18 :
         print(key,":",value)
