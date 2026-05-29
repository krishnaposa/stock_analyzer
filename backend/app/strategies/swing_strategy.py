from app.strategies.base import Strategy

class SwingStrategy(Strategy):

    def evaluate_setup(self):
        return "Swing setup valid"

    def manage_position(self):
        return "Trailing stop updated"
