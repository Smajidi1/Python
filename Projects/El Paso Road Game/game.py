# Greeting the user and asking for their name
print("Welcome to Getting to Know El Paso Better Game!")
name = input("Tell me your name? ")
print(f"Hello, {name}! Let's start the game.")

# Asking if the user is ready to play#
ready = input("Are you ready to play? Type yes or no: ")
if ready.strip().lower() == "yes":
    print("Let's begin!")
    score = 0  # Initialize score variable

    # Question #1
    answer = input("Which interstate connects El Paso and Las Cruces? ")
    if answer.strip().lower() in ["i10", "i-10", "interstate 10"]:
        print("Correct!")
        score += 1
    else:
        print("Nope. The answer is I-10.")


# Question #2
answer = input(
    "Which US highway is known as the Patriot Freeway in El Paso? ")
if answer.strip().lower() in ["us54", "us 54", "us-54", "54"]:
    print("Correct! US 54 is the Patriot Freeway.")
    score += 1
else:
    print("Wrong... The answer is US 54.")

# Question #3
answer = input(
    "Name one nearby city in the El Paso region: "
)

if answer.strip().lower() in [
    "las cruces",
    "ciudad juarez",
    "juarez",
    "sunland park"
]:
    print("Correct! Las Cruces, Ciudad Juarez, and Sunland Park are nearby cities.")
    score += 1
else:
    print("Not quite. Examples include Las Cruces, Ciudad Juarez, and Sunland Park.")

# Question #4
answer = input(
    "Which El Paso border crossing is commonly abbreviated BOTA? "
)

if answer.strip().lower() in [
    "bridge of the americas",
    "bota"
]:
    print("Correct! BOTA stands for Bridge of the Americas.")
    score += 1
else:
    print("Not quite. BOTA stands for Bridge of the Americas.")

# Question #5
answer = input(
    "What is the name of the mountain range that runs through El Paso?")
if answer.strip().lower() in ["franklin mountains", "franklin mountains", "franklin"]:
    print("Correct! The Franklin Mountains run through El Paso.")
    score += 1
else:
    print("Not quite. The answer is the Franklin Mountains.")

# Question #6
answer = input("What is the name of the river that runs through El Paso?")
if answer.strip().lower() in ["rio grande", "rio grande river"]:
    print("Correct! The Rio Grande runs through El Paso.")
    score += 1
else:
    print("Not quite. The answer is the Rio Grande.")

# Question #7
answer = input(
    "What is the name of the historic district in downtown El Paso?")
if answer.strip().lower() in ["el paso downtown historic district", "historic district"]:
    print("Correct! The El Paso Downtown Historic District is located in downtown El Paso.")
    score += 1
else:
    print("Not quite. The answer is the El Paso Downtown Historic District.")

# Question #8
answer = input("What is the name of the famous hotel in downtown El Paso?")
if answer.strip().lower() in ["plaza hotel", "plaza hotel"]:
    print("Correct! The Plaza Hotel is a famous hotel in downtown El Paso.")
    score += 1
else:
    print("Not quite. The answer is the Plaza Hotel.")

# Question #9
answer = input(
    "Approximately how many people live in El Paso city, according to the 2025 official estimate? ")
if answer.strip().lower() in ["680000", "680,000", "approximately 680000", "approximately 680,000"]:
    print("Correct! The estimated population of El Paso is around 680,000.")
    score += 1
else:
    print("Not quite. The estimated population of El Paso is around 680,000.")

# Question #10
answer = input("What is the city’s median age? ")
if answer.strip().lower() in ["34", "34 years", "34 years old"]:
    print("Correct! The median age in El Paso is 34.")
    score += 1
else:
    print("Not quite. The median age in El Paso is 34.")

# Question #11
answer = input(
    "Approximately what percentage of residents identify as Hispanic or Latino? ")
if answer.strip().lower() in ["82", "82%", "approximately 82%", "approximately 82 percent"]:
    print("Correct! Approximately 82% of El Paso residents identify as Hispanic or Latino.")
    score += 1
else:
    print("Not quite. Approximately 82% of El Paso residents identify as Hispanic or Latino.")

# Question #12
answer = input("Approximately what percentage of residents are female? ")
if answer.strip().lower() in ["51", "51%", "approximately 51%", "approximately 51 percent"]:
    print("Correct! Approximately 51% of El Paso residents are female.")
    score += 1
else:
    print("Not quite. The answer is approximately 51%.")

# Question #13
answer = input("What is the median annual household income? ")
if answer.strip().lower() in ["60k", "60,000", "approximately 60k", "approximately 60000", "60000"]:
    print("Correct! The median annual household income in El Paso is approximately $60,000.")
    score += 1
else:
    print("Not quite. The median annual household income in El Paso is approximately $60,000.")

# Question #14
answer = input("What is the median monthly gross rent?")
if answer.strip().lower() in ["1100", "1100$", "approximately 1100$", "approximately 1100 dollars"]:
    print("Correct! The median monthly gross rent in El Paso is approximately $1,100.")
    score += 1
else:
    print(
        "Not quite. The median monthly gross rent in El Paso is approximately $1,100.")

# Question #15
answer = input(
    "Which industry employs the largest number of people in the defined El Paso area?")
if answer.strip().lower() in ["trade", "transportation", "utilities", "manufacturing"]:
    print("Correct! The trade industry employs the largest number of people in the El Paso area.")
    score += 1
else:
    print("Not quite. The answer is the trade industry.")

# Question #16
answer = input(
    "Approximately what percentage of El Paso residents age 5 and older speak a language other than English at home? ")
if answer.strip().lower() in ["66", "66%", "approximately 66%", "approximately 66 percent"]:
    print("Correct! Approximately 66% of El Paso residents age 5 and older speak a language other than English at home.")
    score += 1
else:
    print("Not quite. Approximately 66% of El Paso residents age 5 and older speak a language other than English at home.")

# Question #17
answer = input(
    "Approximately what percentage of El Paso adults age 25 and older have a bachelor's degree or higher? "
)

if answer.strip().lower() in [
    "28",
    "28%",
    "28.1",
    "28.1%",
    "approximately 28%",
    "approximately 28 percent"
]:
    print("Correct! Approximately 28.1% have a bachelor's degree or higher.")
    score += 1
else:
    print("Not quite. The answer is approximately 28.1%.")


# Question #18
answer = input(
    "Approximately what percentage of El Paso residents live below the poverty line? "
)

if answer.strip().lower() in [
    "18",
    "18%",
    "18.4",
    "18.4%",
    "approximately 18%",
    "approximately 18 percent"
]:
    print("Correct! Approximately 18.4% of El Paso residents live below the poverty line.")
    score += 1
else:
    print("Not quite. The answer is approximately 18.4%.")


# Question #19
answer = input(
    "What is the average travel time to work for El Paso workers? "
)

if answer.strip().lower() in [
    "23",
    "23 minutes",
    "23.4",
    "23.4 minutes",
    "approximately 23 minutes"
]:
    print("Correct! The average travel time to work is approximately 23.4 minutes.")
    score += 1
else:
    print("Not quite. The answer is approximately 23.4 minutes.")

# Question #20
answer = input(
    " what is the 2026 federal poverty guideline for a family of four in the United States? "
)

if answer.strip().lower() in [
    "33000",
    "33000$",
    "approximately 33000$",
    "approximately 33000 dollars",
    "33000 dollars"
]:
    print("Correct! The 2026 federal poverty guideline for a family of four in the United States is $33,000.")
    score += 1
else:
    print("Not quite. The answer is $33,000.")

# Final score
print(f"{name}, your final score is {score} out of 20.")
if score == 20:
    print("Perfect score! You know El Paso very well.")
elif score >= 15:
    print("Great work! You have strong knowledge of El Paso.")
elif score >= 10:
    print("Good start! A little more practice will help.")
else:
    print("Keep practicing. These questions will become easier!")
