from abc import ABC, abstractmethod

class Strategy(ABC):

    @abstractmethod
    def evaluate_setup(self):
        pass

    @abstractmethod
    def manage_position(self):
        pass
