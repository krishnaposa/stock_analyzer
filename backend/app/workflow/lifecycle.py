from enum import Enum

class LifecyclePhase(str, Enum):
    OPENED = "OPENED"
    THETA_DECAY = "THETA_DECAY"
    DEFENSIVE = "DEFENSIVE"
    EXIT_NOW = "EXIT_NOW"
