import flet as ft
import random

def main(page: ft.Page):
    page.title = "QUIZ APP - NICOLE, KOEY & ELBA"
    page.bgcolor = "#CBE6F5"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    questions = ["The female of what animal species is called a ewe?", "What is the numeric value of the Roman numeral L?", "Bern is the capital of what European country?", "How many justices serve on the US Supreme Court?", "What is the sum of 11.5 and -14?", "Mark Twain is the pseudonym of what famous American author?", "The Strait of Magellan runs through the southern tip of what continent?", "What man who later became US president represented the British soldiers after the Boston Massacre?", "TRUE or FALSE: Light is the only thing that can escape a black hole", " Is 'MONSTERS' the subject in the following sentence?: 'The idea of monsters living under his bed kept Kyle awake at night.' "]
    answers = [["Sheep","Goat","Horse","Cow"], ["10","50","100","500"], ["Switzerland","Austria","Belgium","Sweden"], ["Seven","Nine","Ten","Eleven"], ["-3.5","-2.5","2.5","3.5"], ["Samuel Clemens","Ernest Hemingway","Charles Dickens","F. Scott Fitzgerald"], ["South America","Africa","Europe","Australia"], ["John Adams","George Washington","Thomas Jefferson","Abraham Lincoln"], ["True","Sometimes","Only at night","False"], ["True","Maybe","Sometimes","False"]]
    correct_answers = ["Sheep", "50", "Switzerland", "Nine", "-2.5", "Samuel Clemens", "South America", "John Adams", "False","False"]

    order = []
    questionnumber = 0
    score = 0
    current_correct = ""

    title = ft.Text("📝 'Are You Smarter Than a 5th Grader? 🍎", size=40, weight=ft.FontWeight.BOLD, color="#133C73")
    questiontext = ft.Text("",size=31, color="#15203D" )
    resulttext = ft.Text("", size=30, color="#A43265", weight=ft.FontWeight.BOLD)
    scoretext = ft.Text("SCORE: 0", size=30)

    def start_quiz(e):
        nonlocal order, questionnumber, score
        order = list(range(0,10))
        random.shuffle(order)

        questionnumber = 0
        score = 0
        scoretext.value = "SCORE: 0"

        start_but.visible = False
        restart_but.visible = False
        show_the_question()

    def show_the_question():
        nonlocal current_correct
        if questionnumber == 10:
            questiontext.value = "You've FINISHED the quizz! You're smarter than a 5th grader YAY 😋!"
            resulttext.value = f"FINAL SCORE: {score}/10"
            hide_buttons()
            restart_but.visible = True
            page.update()
            return

        index = order[questionnumber]
        questiontext.value = questions[index]

        button_1.content.value = answers[index][0]
        button_2.content.value = answers[index][1]
        button_3.content.value = answers[index][2]
        button_4.content.value = answers[index][3]
        current_correct = correct_answers[index]
        show_buttons()

        resulttext.value = ""
        page.update()

    def check_answ(choice):
        nonlocal score
        if choice == current_correct:
            resulttext.value = "That's RIGHT! You're so smartt 🥳"
            score = score + 1
        else:
            resulttext.value = f"That's WRONGG! The right answer was: {current_correct}"
        scoretext.value = f"SCORE: {score}"
        hide_buttons()
        next_button.visible = True
        page.update()

    def gotonext(e):
        nonlocal questionnumber
        questionnumber = questionnumber + 1
        next_button.visible = False
        show_the_question()

    def hintinghint(e):
        removed = 0
        if button_1.content.value != current_correct and removed < 2:
            button_1.visible = False
            removed = removed + 1
        if button_2.content.value != current_correct and removed < 2:
            button_2.visible = False
            removed = removed + 1
        if button_3.content.value != current_correct and removed < 2:
            button_3.visible = False
            removed = removed + 1
        if button_4.content.value != current_correct and removed < 2:
            button_4.visible = False
            removed = removed + 1
        page.update()

    def restarting(e):
        start_but.visible = True
        restart_but.visible = False
        questiontext.value = ""
        resulttext.value = ""
        scoretext.value = "SCORE: 0"
        page.update()

    def hide_buttons():
        button_1.visible = False
        button_2.visible = False
        button_3.visible = False
        button_4.visible = False
        hintButton.visible = False

    def show_buttons():
        button_1.visible = True
        button_2.visible = True
        button_3.visible = True
        button_4.visible = True
        hintButton.visible = True

    def answer_A(e): check_answ(button_1.content.value)
    def answer_B(e): check_answ(button_2.content.value)
    def answer_C(e): check_answ(button_3.content.value)
    def answer_D(e): check_answ(button_4.content.value)

    start_but = ft.Button(content=ft.Text("Start Quiz", size=25), on_click=start_quiz, width=400, height=60)
    restart_but = ft.Button(content="Restart Quiz", on_click=restarting, visible=False)

    button_1 = ft.Button(content=ft.Text("A", size=22), on_click=answer_A, width=400, height=60)
    button_2 = ft.Button(content=ft.Text("B", size=22), on_click=answer_B, width=400, height=60)
    button_3 = ft.Button(content=ft.Text("C", size=22), on_click=answer_C, width=400, height=60)
    button_4 = ft.Button(content=ft.Text("D", size=22), on_click=answer_D, width=400, height=60)

    next_button = ft.Button(content="NEXT QUESTION -->", on_click=gotonext, visible=False, width=300, height=40)
    hintButton = ft.Button(content="GET A HINT?? [50/50 chance]", on_click=hintinghint, bgcolor="#B1DF9D", color="#028043", width=300, height=40)
    hide_buttons()

    page.add(title, start_but, questiontext, button_1, button_2, button_3, button_4, hintButton, next_button, resulttext, scoretext,restart_but)
ft.run(main)