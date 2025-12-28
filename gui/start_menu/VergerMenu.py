from business.services.VergerService import VergerService
from gui.GUI import GUI


class VergerMenu:

    def display(self) -> None:
        GUI.display(
            '''
                    ----------------------------------------------
                    --- VERGER : Alcool & Jare ---
                    ----------------------------------------------
                    [1] TOP 10 vins
                    [2] TOP vins par saison
        '''
        )
        choice = GUI.input("Select your wish? ").strip().upper()

        if choice == "1":
            self.printTop10()
        elif choice == "2":
            self.printTop10BySeason()
        else:
            GUI.display("Choix invalide.")

    def printTop10(self):
        fruits = VergerService.getBestWinesTop10()

        if not fruits:
            GUI.display("Aucun fruit disponible pour le classement.")
            return

        menu = (
            "\n==============================================\n"
            " TOP 10 – MEILLEURS FRUITS (ALCOOL)\n"
            "==============================================\n"
            " # | Fruit        | Alcool Price | Season\n"
            "----------------------------------------------\n"
        )

        i = 1
        for fruit in fruits:
            menu += (
                f" {i:>2} | "
                f"{fruit.name:<12} | "
                f"{fruit.alcool_price:>12.2f} | "
                f"{fruit.season or '-'}\n"
            )
            i += 1

        menu += "==============================================\n"

        GUI.display(menu)

    def printTop10BySeason(self):
        season = GUI.input("Enter season (SPRING / SUMMER / FALL / WINTER): ").strip().upper()

        fruits = VergerService.getBestWinesTop10BySeason(season)

        if not fruits:
            GUI.display(f"Aucun fruit disponible pour la saison '{season}'.")
            return

        menu = (
            "\n==============================================\n"
            f" TOP 10 – MEILLEURS FRUITS (ALCOOL) [{season}]\n"
            "==============================================\n"
            " # | Fruit        | Alcool Price | Season\n"
            "----------------------------------------------\n"
        )

        i = 1
        for fruit in fruits:
            menu += (
                f" {i:>2} | "
                f"{fruit.name:<12} | "
                f"{fruit.alcool_price:>12.2f} | "
                f"{fruit.season or '-'}\n"
            )
            i += 1

        menu += "==============================================\n"

        GUI.display(menu)

