from app.strategies.base import Strategy

class PutCreditSpreadStrategy(Strategy):

    def evaluate_setup(self):
        return "PCS setup valid"

    def manage_position(self):
        return "Theta decay healthy"
