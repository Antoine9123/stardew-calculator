from gui.GUI import GUI
from gui.start_menu.VergerMenu import VergerMenu


class StartMenu:
    @staticmethod
    def displayMenu() -> None:
        GUI.display(
            f'''
            ----------------------------------------------
            Hello, welcome to the Stardew Valley calculator !
            Here is the few action you can do :
            
            [1] VERGER : Alcool & Jare
            [0] (a definir)
            
            [A] 

''')
        choice = GUI.input("Which would you like to do? ").strip().upper()

        if choice == "1":
            vergerMenu = VergerMenu()
            vergerMenu.display()


        else:
            print("Choix invalide")


