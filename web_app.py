import streamlit as st

# Create the game's temporary memory
if "score" not in st.session_state:
    st.session_state.score = 0

if "question_number" not in st.session_state:
    st.session_state.question_number = 1

if "answered" not in st.session_state:
    st.session_state.answered = False


st.title("Hey You! How well do you know EP?")
st.write("Learn El Paso's roads, landmarks, and city facts through active recall.")

name = st.text_input("What is your name?")

if name:
    st.write(f"Welcome, {name}!")

    st.subheader(
        f"Question {st.session_state.question_number} of 30"
    )
    progress = st.session_state.question_number / 30
    st.progress(progress)

    # Question 1
    if st.session_state.question_number == 1:

        with st.form("question_1_form"):
            answer = st.text_input(
                "Which interstate connects El Paso and Las Cruces?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "i10",
                "i-10",
                "interstate 10"
            ]:
                st.success(
                    "Correct! Interstate 10 connects El Paso and Las Cruces."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Nope. The answer is Interstate 10.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_2"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 2
    elif st.session_state.question_number == 2:

        with st.form("question_2_form"):
            answer = st.text_input(
                "Which US highway is known as the Patriot Freeway in El Paso?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "us54",
                "us 54",
                "us-54",
                "54"
            ]:
                st.success(
                    "Correct! US 54 is the Patriot Freeway."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Are you kookoo? The answer is US 54 (I didn't say that, but you might be).")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_3"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 3
    elif st.session_state.question_number == 3:

        with st.form("question_3_form"):
            answer = st.text_input(
                "Name one nearby city in the El Paso region:"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "las cruces",
                "ciudad juarez",
                "juarez",
                "sunland park"
            ]:
                st.success(
                    "Correct! Examples include Las Cruces, "
                    "Ciudad Juarez, and Sunland Park."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Learn how to read a map, they are Las Cruces, "
                    "Ciudad Juarez, and Sunland Park."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_4"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 4
    elif st.session_state.question_number == 4:

        with st.form("question_4_form"):
            answer = st.text_input(
                "Which El Paso border crossing is commonly abbreviated BOTA?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "bridge of the americas",
                "bridges of the americas",
                "bota"
            ]:
                st.success(
                    "Correct! BOTA stands for Bridge of the Americas."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Ummm I didn't know that either. BOTA stands for Bridge of the Americas."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_5"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 5
    elif st.session_state.question_number == 5:

        with st.form("question_5_form"):
            answer = st.text_input(
                "What mountain range runs through El Paso?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "franklin mountains",
                "franklin mountain",
                "franklin"
            ]:
                st.success(
                    "Correct! The Franklin Mountains run through El Paso."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Not quite. The answer is the Franklin Mountains."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_6"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 6
    elif st.session_state.question_number == 6:

        with st.form("question_6_form"):
            answer = st.text_input(
                "What river runs through the El Paso region?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "rio grande",
                "rio grande river"
            ]:
                st.success(
                    "Correct! The Rio Grande runs through the El Paso region."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "You didn't know that either?! It's Rio Grande."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_7"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 7
    elif st.session_state.question_number == 7:

        with st.form("question_7_form"):
            answer = st.text_input(
                "What plaza in downtown El Paso is known for its alligator sculpture and central location?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "san jacinto plaza",
                "el paso plaza",
                "plaza"
            ]:
                st.success(
                    "Correct! san jacinto plaza is known for its alligator sculpture and central location."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "What else would it be?! The answer is san jacinto plaza."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_8"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 8
    elif st.session_state.question_number == 8:

        with st.form("question_8_form"):
            answer = st.text_input(
                "How many major higher education institutions are in El Paso?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "3",
                "three"
            ]:
                st.success(
                    "Correct! There are three major higher education institutions in El Paso."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Seems like you don't like to try. The answer is three."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_9"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 9
    elif st.session_state.question_number == 9:

        with st.form("question_9_form"):
            answer = st.radio(
                "Which highway runs east and west through the middle of El Paso?",
                ["I-10", "Loop 375", "US-54", "Montana Avenue"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "I-10":
                st.success("Correct! I-10 runs east and west through El Paso.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is I-10.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_10"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 10
    elif st.session_state.question_number == 10:

        with st.form("question_10_form"):
            answer = st.radio(
                "Which road is also known as Transmountain Road?",
                ["Mesa Street", "Zaragoza Road", "Loop 375", "Dyer Street"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Loop 375":
                st.success(
                    "Correct! Loop 375 is also known as Transmountain Road.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is Loop 375.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_11"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 11
    elif st.session_state.question_number == 11:

        with st.form("question_11_form"):
            answer = st.radio(
                "Which major road runs along the west side and goes toward UTEP?",
                ["Dyer Street", "Mesa Street", "Montana Avenue", "Zaragoza Road"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Mesa Street":
                st.success(
                    "Correct! Mesa Street runs along the west side and toward UTEP.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("No. The answer is Mesa Street.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_12"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 12
    elif st.session_state.question_number == 12:

        with st.form("question_12_form"):
            answer = st.radio(
                "Which road is one of the main routes in Northeast El Paso?",
                ["Resler Drive",
                    "Sunland Park Drive", "Doniphan Drive", "Dyer Street"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Dyer Street":
                st.success(
                    "Correct! Dyer Street is a main route in Northeast El Paso.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "Right!!! How am I supposed to know. The answer is Dyer Street.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_13"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 13
    elif st.session_state.question_number == 13:

        with st.form("question_13_form"):
            answer = st.radio(
                "Which road is a major east-side road near many neighborhoods and shopping areas?",
                ["Zaragoza Road", "Doniphan Drive",
                    "Mesa Street", "Paisano Drive"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Zaragoza Road":
                st.success("Correct! Zaragoza Road is a major east-side road.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is Zaragoza Road.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_14"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 14
    elif st.session_state.question_number == 14:

        with st.form("question_14_form"):
            answer = st.radio(
                "Which road goes through central El Paso and is named after the state of Montana?",
                ["Mesa Street", "Montana Avenue", "Alameda Avenue", "Redd Road"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Montana Avenue":
                st.success(
                    "Could it be anymore obvious?!")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error(
                    "I dont know what to say to you ._. The answer is Montana Avenue.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_15"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 15
    elif st.session_state.question_number == 15:

        with st.form("question_15_form"):
            answer = st.radio(
                "Which road is close to the border and runs through parts of South-Central El Paso?",
                ["Resler Drive", "Dyer Street",
                    "Paisano Drive", "Sunland Park Drive"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Paisano Drive":
                st.success("Correct! Paisano Drive runs near the border.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is Paisano Drive.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_16"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 16
    elif st.session_state.question_number == 16:

        with st.form("question_16_form"):
            answer = st.radio(
                "Which major highway connects El Paso toward Las Cruces, New Mexico?",
                ["I-10", "Loop 375", "US-54", "Border Highway"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "I-10":
                st.success("Correct! I-10 connects El Paso toward Las Cruces.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("You really need to start driving on I-10.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_17"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 17
    elif st.session_state.question_number == 17:

        with st.form("question_17_form"):
            answer = st.radio(
                "Which highway is often used to travel between Northeast El Paso and Central El Paso?",
                ["US-54", "Mesa Street", "Redd Road", "Doniphan Drive"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "US-54":
                st.success(
                    "Correct! US-54 connects Northeast and Central El Paso.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Remember, it's US-54, the Patriot Highway.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_18"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 18
    elif st.session_state.question_number == 18:

        with st.form("question_18_form"):
            answer = st.radio(
                "Which road is commonly associated with the Upper Valley area?",
                ["Montana Avenue", "Doniphan Drive", "Dyer Street",
                    "Zaragoza Road"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Doniphan Drive":
                st.success(
                    "Correct! Doniphan Drive is associated with the Upper Valley.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is Doniphan Drive.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_19"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 19
    elif st.session_state.question_number == 19:

        with st.form("question_19_form"):
            answer = st.radio(
                "Which road is close to Sunland Park Mall and the west side of El Paso?",
                ["Sunland Park Drive", "Alameda Avenue",
                    "Dyer Street", "Zaragoza Road"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Sunland Park Drive":
                st.success(
                    "Correct! Sunland Park Drive is near Sunland Park Mall.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("The answer is Sunland Park Drive.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_20"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 20
    elif st.session_state.question_number == 20:

        with st.form("question_20_form"):
            answer = st.radio(
                "Which road is a major route in the Lower Valley area?",
                ["Alameda Avenue", "Resler Drive", "Redd Road", "Mesa Street"],
                index=None
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer == "Alameda Avenue":
                st.success(
                    "Correct! Alameda Avenue is a major Lower Valley route.")

                if not st.session_state.answered:
                    st.session_state.score += 1

            else:
                st.error("Not quite. The answer is Alameda Avenue.")

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_21"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 21
    elif st.session_state.question_number == 21:

        with st.form("question_21_form"):
            answer = st.text_input(
                "Approximately what is El Paso's median age?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "34",
                "34 years",
                "34 years old",
                "approximately 34",
                "about 34"
            ]:
                st.success(
                    "Correct! El Paso's median age is approximately 34."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "Ummm lets try that again."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_22"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 22
    elif st.session_state.question_number == 22:

        with st.form("question_22_form"):
            answer = st.text_input(
                "Approximately what percentage of El Paso residents "
                "identify as Hispanic or Latino?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "81.2",
                "81.2%",
                "81",
                "81%",
                "82",
                "82%",
                "approximately 81%",
                "approximately 82%"
            ]:
                st.success(
                    "Correct! Approximately 81.2% of El Paso residents "
                    "identify as Hispanic or Latino."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "You must not be paying attention to your surroundings."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_23"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 23
    elif st.session_state.question_number == 23:

        with st.form("question_23_form"):
            answer = st.text_input(
                "Approximately what percentage of El Paso residents "
                "are female?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "50.7",
                "50.7%",
                "51",
                "51%",
                "approximately 51%",
                "approximately 51 percent"
            ]:
                st.success(
                    "Correct! Approximately 50.7% of El Paso residents "
                    "are female."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "Go Ladies! The answer is approximately 50.7%."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_24"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 24
    elif st.session_state.question_number == 24:

        with st.form("question_24_form"):
            answer = st.text_input(
                "What is El Paso's approximate median annual "
                "household income?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "59745",
                "59,745",
                "$59,745",
                "60000",
                "60,000",
                "$60,000",
                "60k",
                "$60k",
                "approximately 60000",
                "approximately 60,000",
                "approximately $60,000"
            ]:
                st.success(
                    "Correct! El Paso's median household income is "
                    "$59,745, or approximately $60,000."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "Not quite. The answer is $59,745, or approximately "
                    "$60,000."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_25"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 25
    elif st.session_state.question_number == 25:

        with st.form("question_25_form"):
            answer = st.text_input(
                "What is El Paso's approximate median monthly gross rent?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "1073",
                "1,073",
                "$1,073",
                "1100",
                "1,100",
                "$1,100",
                "approximately 1073",
                "approximately $1,073",
                "approximately 1100",
                "approximately $1,100"
            ]:
                st.success(
                    "Correct! The median monthly gross rent is $1,073, "
                    "or approximately $1,100."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "U mean to tell me you don't know this? The answer is $1,073, or approximately $1,100."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_26"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 26
    elif st.session_state.question_number == 26:

        with st.form("question_26_form"):
            answer = st.text_input(
                "Approximately what percentage of El Paso residents "
                "age 5 and older speak a language other than English "
                "at home?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "65.9",
                "65.9%",
                "66",
                "66%",
                "approximately 66%",
                "approximately 66 percent"
            ]:
                st.success(
                    "Correct! Approximately 65.9% speak a language "
                    "other than English at home."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "It's not your fault. I thought it was 100%."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_27"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 27
    elif st.session_state.question_number == 27:

        with st.form("question_27_form"):
            answer = st.text_input(
                "Approximately what percentage of El Paso adults "
                "age 25 and older have a bachelor's degree or higher?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "28.1",
                "28.1%",
                "28",
                "28%",
                "approximately 28%",
                "approximately 28 percent"
            ]:
                st.success(
                    "Correct! Approximately 28.1% have a bachelor's "
                    "degree or higher."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "NOPE, you got that wrong."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_27"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 28
    elif st.session_state.question_number == 28:

        with st.form("question_28_form"):
            answer = st.text_input(
                "Approximately what percentage of El Paso residents "
                "live below the poverty line?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "18.4",
                "18.4%",
                "18",
                "18%",
                "approximately 18%",
                "approximately 18 percent"
            ]:
                st.success(
                    "Correct! Approximately 18.4% of El Paso residents "
                    "live below the poverty line."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "Do you even know what poverty is?"
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_29"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 29
    elif st.session_state.question_number == 29:

        with st.form("question_29_form"):
            answer = st.text_input(
                "What is the mean travel time to work for El Paso workers?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "23.4",
                "23.4 minutes",
                "23",
                "23 minutes",
                "approximately 23 minutes",
                "about 23 minutes"
            ]:
                st.success(
                    "Correct! The mean travel time to work is "
                    "approximately 23.4 minutes."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "I don't think you drive."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            if st.button("Next question", key="next_30"):
                st.session_state.question_number += 1
                st.session_state.answered = False
                st.rerun()

    # Question 30
    elif st.session_state.question_number == 30:

        with st.form("question_30_form"):
            answer = st.text_input(
                "What is the 2026 federal poverty guideline for a "
                "family of four in the 48 contiguous United States?"
            )
            submitted = st.form_submit_button("Check answer")

        if submitted:
            if answer.strip().lower() in [
                "33000",
                "33,000",
                "$33000",
                "$33,000",
                "33000 dollars",
                "33,000 dollars",
                "approximately 33000",
                "approximately 33,000",
                "approximately $33,000"
            ]:
                st.success(
                    "Correct! The 2026 federal poverty guideline for "
                    "a family of four is $33,000."
                )

                if not st.session_state.answered:
                    st.session_state.score += 1
            else:
                st.error(
                    "It's $33,000."
                )

            st.session_state.answered = True

        if st.session_state.answered:
            st.success(
                f"Game completed! Your final score is "
                f"{st.session_state.score} out of 30."
            )

            if st.session_state.score == 30:
                st.write("Perfect score! You must be an EP Native.")
            elif st.session_state.score >= 23:
                st.write(
                    "Great work! You have strong knowledge of El Paso."
                )
            elif st.session_state.score >= 15:
                st.write(
                    "Good start! A little more practice will help, let's start by driving around."
                )
            else:
                st.write(
                    "Maybe EP isn't the place for you!"
                )
            if st.button("Play again"):
                st.session_state.score = 0
                st.session_state.question_number = 1
                st.session_state.answered = False
                st.rerun()
