import admin
import quiz
import leaderboard
import sqlite3 as db
import os

def clear():
    """Clear screen safely across platforms."""
    os.system("cls" if os.name == "nt" else "clear")


def main():
    try:
        conn = db.connect("quiz.db")   
        while True:
            try:
                clear()
                choice = int(input('''
        Main Menu
                         
        1) Login
        2) Play Quiz
        3) Show Leader Board
        4) Exit
                         
        Enter your choice: '''))
                
                if choice == 1:
                    admin.auth(conn)
                elif choice == 2:
                    quiz.quizGame(conn)
                elif choice == 3:
                    leaderboard.printLeaderBoard(conn)
                elif choice == 4:
                    print("Exiting... Goodbye!")
                    break
                else:
                    print("Invalid Choice. Please try again.")
                    input("Press Enter to continue...")

            except ValueError:
                print("Please enter a valid number (1-4).")
                input("Press Enter to continue...")
            except Exception as e:
                print(f"Error in menu: {e}")
                input("Press Enter to continue...")

    except Exception as e:
        print(f"Database connection error: {e}")
    finally:
        try:
            conn.close()
        except:
            pass


if __name__ == "__main__":
    main()
