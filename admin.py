import quizmgmt
import os

def clear():
    """Clear screen safely across OS."""
    os.system("cls" if os.name == "nt" else "clear")


def auth(conn):
    try:
        cur = conn.cursor()
        clear()
        un = input("Enter Username: ")
        pwd = input("Enter Password: ")

        qry = f"""select username,role 
                  from login 
                  where username='{un}' and password='{pwd}' and status='active'"""
        cur.execute(qry)
        rs = cur.fetchone()

        if rs is None:
            print("Invalid Username or Password")
        else:
            print(f"Welcome {un}")
            manageAdmin(un, conn)

    except Exception as e:
        print(f"Error in auth: {e}")
    finally:
        clear()
        try:
            cur.close()
        except:
            pass


def manageAdmin(un, conn):
    while True:
        try:
            clear()
            choice = int(input('''
                Admin Menu
                               
                1) Manage Quiz
                2) Create New Admin
                3) Change Own Password
                4) Exit
                               
                Enter your choice: '''))

            clear()
            if choice == 1:
                quizmgmt.QuizMgmt(conn)
            elif choice == 2:
                createNewAdmin(conn)
            elif choice == 3:
                changePassword(un, conn)
            elif choice == 4:
                return
            else:
                print("Invalid Choice, please select again.")

        except ValueError:
            print("Please enter a valid number.")
        except Exception as e:
            print(f"Error in manageAdmin: {e}")


def createNewAdmin(conn):
    try:
        clear()
        cur = conn.cursor()
        un = input("Enter Username: ")
        pwd = input("Enter Password: ")
        cnfpwd = input("Retype Password: ")

        if pwd == cnfpwd:
            qry = f"insert into login values('{un}','{pwd}','admin','active')"
            cur.execute(qry)
            conn.commit()
            print("New admin created successfully.")
        else:
            print("Password not matched")

    except Exception as e:
        print(f"Error in createNewAdmin: {e}")
        conn.rollback()
    finally:
        try:
            cur.close()
        except:
            pass


def changePassword(un, conn):
    try:
        clear()
        cur = conn.cursor()
        pwd = input("Enter New Password: ")
        cnfpwd = input("Retype Password: ")

        if pwd == cnfpwd:
            qry = f"update login set password='{pwd}' where username='{un}'"
            cur.execute(qry)
            conn.commit()
            print("Password changed successfully.")
        else:
            print("Password not matched")

    except Exception as e:
        print(f"Error in changePassword: {e}")
        conn.rollback()
    finally:
        try:
            cur.close()
        except:
            pass
