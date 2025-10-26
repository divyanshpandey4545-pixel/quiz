import os

def clear():
    """Clear screen across platforms."""
    os.system("cls" if os.name == "nt" else "clear")


def printLeaderBoard(conn):
    cur = None
    try:
        clear()
        cur = conn.cursor()
        qry = "select * from leaderboard order by score desc limit 5"
        cur.execute(qry)
        rs = cur.fetchall()

        print("-" * 50)
        print("{0:<5} {1:<15} {2:>5} {3:>5}".format(*("Uid", "Name", "Limit", "Score")))
        print("-" * 50)

        if not rs:
            print("No records found in leaderboard.")
        else:
            for rec in rs:
                try:
                    print("{0:<5} {1:<15} {2:>5} {3:>5}".format(*rec))
                except Exception:
                    print(" Skipping invalid record:", rec)

        print("-" * 50)
        input("Press any key to continue...")

    except Exception as e:
        print(f"Error in printLeaderBoard: {e}")
    finally:
        if cur:
            cur.close()
