from business.services.CropService import CropService


class CropCalculator:

        @staticmethod
        def getProductivityByTilesAndCrops(name, days: int, tiles: int):
            incomes = (tiles * CropService.getPriceByDayByName(name, days))

            return incomes