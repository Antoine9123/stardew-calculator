from database.db_run import init_db
from gui.start_menu.StartMenu import StartMenu


def config():
    init_db()

def main():
    config()
    StartMenu.displayMenu()

if __name__ == '__main__':
    main()

