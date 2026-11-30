roads = ["I-10", "US 54", "Loop 375"]
for road in roads:
    print(road)

questions = [
    "Which interstate connects El Paso and Las Cruces?",
    "Which US highway is known as the Patriot Freeway?"
]

for question in questions:
    answer = input(question + " ")
    print(f"You answered: {answer}")
