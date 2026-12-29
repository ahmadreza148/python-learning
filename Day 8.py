names = ["ahmad","ali","abol","sara","amin"]
print(names[0])
print(names[2])
print(names[-1])
print(len(names))

print("-----------------")

games = ["Minecraft", "GTA", "FIFA"]
games.append("PUBG")
games.insert(1,"VALORANT")
games.remove("GTA")
print(games)

print("-----------------")

scores = [15, 18, 12, 20, 17]
x = sum(scores) 
y = len(scores)
print(x)
print(y)
print(max(scores))
print(x/y) 

print("-----------------")

scores = [15, 20, 12, 18]
print(15 in scores)
scores.sort()
print(scores)
print(max(scores))
print(min(scores))
a = sum(scores)
b = len(scores)
print(a/b)