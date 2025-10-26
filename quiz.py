import os
import random

def clear():
    """Clear screen across platforms."""
    os.system("cls" if os.name == "nt" else "clear")


def quizGame(conn):
    cur = None
    try:
        clear()
        print("Quiz Game")

        try:
            limit = int(input("No of questions in quiz -> "))
            if limit <= 0:
                print("Limit must be greater than 0.")
                return
        except ValueError:
            print("Invalid input. Please enter a number.")
            return

        name = input("Please enter your name -> ").strip()
        if not name:
            print("Name cannot be empty.")
            return

        print(f"Welcome {name}, press Enter to start quiz")
        input()
        clear()

        qry = "select * from questions ORDER BY RANDOM()"
        cur = conn.cursor()
        cur.execute(qry)
        all_questions = cur.fetchall()

        if not all_questions:
            print("No questions available in the database.")
            return

        qgen = (ques for ques in all_questions)
        counter = 1
        score = 0
        qnum = (n for n in range(1, limit + 1))

        while counter <= limit:
            try:
                qnumgen = next(qnum)
                q = next(qgen)
            except StopIteration:
                print("Not enough questions in the database.")
                break

            clear()
            print(f"""\n{qnumgen}: {q[1]}
                  
a) {q[2]}    b) {q[3]}

c) {q[4]}    d) {q[5]}

""")

            correct = q[6]
            choice = input("Enter your choice: ").title().strip()

            if choice == correct:
                score += 1
                print("\nYour answer is correct ")
            else:
                print("\nYour answer is wrong ")
                print(f"Correct answer was: {correct}")

            counter += 1
            input("Press Enter to continue...")

        print(f"\n{name}, your score is {score} out of {limit}")
        input("Press any key to continue...")

        try:
            savescore=f"insert into leaderboard(name,qlimit,score) values('{name}',{limit},{score})"
            cur.execute(savescore)
            conn.commit()
            cur.close()
            print("Score saved to leaderboard.")
        except Exception as e:
            print(f"Could not save score: {e}")
            conn.rollback()

    except Exception as e:
        print(f"Error in quizGame: {e}")
    finally:
        if cur:
            cur.close()


    