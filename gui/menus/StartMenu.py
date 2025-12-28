from gui.GUI import GUI
from gui.menus import VergerMenu, CropMenu


class StartMenu:
    @staticmethod
    def displayMenu() -> None:
        while True:
            GUI.display(
                '''
                ----------------------------------------------
                Hello, welcome to the Stardew Valley calculator !
                Here is the few action you can do :

                [1] VERGER : Alcool & Jare
                [2] CROPS : Champs & Productivity
                
                name, price, normal_price, silver_price, gold_price, jare_price, growing_time, 
                isAutomn, isWinter, isSummer, isSpring, produce_more, 
                
                [Q] QUITTER

                '''
            )

            choice = GUI.input("Which would you like to do? ").strip().upper()

            if choice == "1":
                vergerMenu = VergerMenu.VergerMenu()
                vergerMenu.display()

            elif choice == "2":
                cropMenu = CropMenu.CropMenu()
                cropMenu.display()

            elif choice == "Q":
                GUI.display("Goodbye 👋")
                break

            else:
                GUI.display("Choix invalide. Veuillez réessayer.")



