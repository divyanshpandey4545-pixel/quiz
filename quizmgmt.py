import os

def loadQuestions(conn):
    cur = None
    try:
        cur = conn.cursor()
        filename = input("Enter file name: ")
        if not os.path.exists(filename):
            print("File not found.")
            return

        with open(filename, "r") as fp:
            qry = """insert into questions(ques,a,b,c,d,correct,hint,explanation) values"""
            c = 0
            for i in fp.readlines():
                if c == 0:
                    pass  
                else:
                    parts = i.strip().split(",")
                    if len(parts) < 9:  
                        print(f"Skipping invalid row: {i}")
                        continue
                    qry += """('{0}','{1}','{2}','{3}','{4}','{5}','{6}','{7}'),""".format(*parts[1:])
                c += 1

        qry = qry.rstrip(",")
        if c > 1:  
            cur.execute(qry)
            conn.commit()
            print("Questions uploaded...")
        else:
            print("No questions to upload.")
    except Exception as e:
        print(f"Error in loadQuestions: {e}")
        conn.rollback()
    finally:
        if cur:
            cur.close()


def addQuestion(conn):
    cur = None
    try:
        cur = conn.cursor()
        tup = ("Question", "Option1", "Option2", "Option3", "Option4", "Correct", "Hint", "Explanation")
        lst = []
        for i in tup:
            lst.append(input(f"Enter {i}: "))

        qry = """insert into questions(ques,a,b,c,d,correct,hint,explanation) 
        values('{0}','{1}','{2}','{3}','{4}','{5}','{6}','{7}')""".format(*lst)
        cur.execute(qry)
        conn.commit()
        print("Question uploaded successfully.")
    except Exception as e:
        print(f"Error in addQuestion: {e}")
        conn.rollback()
    finally:
        if cur:
            cur.close()


def deleteQuestion(conn):
    cur = None
    try:
        cur = conn.cursor()
        choice = int(input("""
        1) Remove all Questions
        2) Remove Selected Question
        Enter your choice: """))

        if choice == 1:
            qry = "delete from questions"
            cur.execute(qry)
            conn.commit()
            try:
                qry = "update sqlite_sequence set seq=0 where name='questions'"
                cur.execute(qry)
                conn.commit()
            except Exception:
                pass
            print("All questions deleted.")
        elif choice == 2:
            try:
                qno = int(input("Enter question number you want to delete: "))
                qry = f"delete from questions where qno={qno}"
                cur.execute(qry)
                if cur.rowcount > 0:
                    conn.commit()
                    print("Question deleted.")
                else:
                    print("Question not found.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        else:
            print("Invalid choice.")
    except Exception as e:
        print(f"Error in deleteQuestion: {e}")
        conn.rollback()
    finally:
        if cur:
            cur.close()


def showAllQuestion(conn):
    cur = None
    try:
        cur = conn.cursor()
        qry = "select * from questions"
        cur.execute(qry)
        rs = cur.fetchall()
        if not rs:
            print("No questions available.")
            return
        for q in rs:
            print("""
            Q{0:<2}- {1:<60} 
                 a) {2:<20} b) {3:<20} 
                 c) {4:<20} d) {5:<20} 
               Ans) {6:<20}""".format(*q))
    except Exception as e:
        print(f"Error in showAllQuestion: {e}")
    finally:
        if cur:
            cur.close()


def QuizMgmt(conn):
    while True:
        try:
            choice = int(input('''
                Manage Quiz Menu
                               
                1) Load Questions From CSV
                2) Add Question
                3) Delete Question
                4) Show All Questions
                5) Exit
                               
                Enter your choice: '''))
            if choice == 1:
                loadQuestions(conn)
            elif choice == 2:
                addQuestion(conn)
            elif choice == 3:
                deleteQuestion(conn)
            elif choice == 4:
                showAllQuestion(conn)
            elif choice == 5:
                break
            else:
                print("Invalid Choice, please try again.")
        except ValueError:
            print("Please enter a valid number.")
        except Exception as e:
            print(f"Error in QuizMgmt: {e}")


if __name__ == "__main__":
    print("This module should be imported and run with a database connection.")
