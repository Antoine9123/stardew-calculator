from model.dao.FruitRepository import FruitRepository


class VergerService:

    @staticmethod
    def getBestWinesTop10():
        return FruitRepository.getTop10ByAlcoolPrice()

    @staticmethod
    def getBestWinesTop10BySeason(season: str):
        return FruitRepository.getTop10BySeason(season)
