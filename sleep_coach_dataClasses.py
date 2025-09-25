#sleep_coach_dataclases.py
from typing import List, Optional
from dataclasses import dataclass
from enum import Enum

# Modelos de datos
class Chronotype(Enum):
    MORNING_LARK = "morning_lark"  # Alondra matutina
    NIGHT_OWL = "night_owl"       # Búho nocturno
    INTERMEDIATE = "intermediate"  # Intermedio

class SleepGoal(Enum):
    BETTER_QUALITY = "better_quality"
    MORE_ENERGY = "more_energy"
    WEIGHT_LOSS = "weight_loss"
    STRESS_REDUCTION = "stress_reduction"
    ATHLETIC_PERFORMANCE = "athletic_performance"
    COGNITIVE_PERFORMANCE = "cognitive_performance"

@dataclass
class UserProfile:
    name: str
    age: int
    chronotype: Chronotype
    current_bedtime: str  # "22:30"
    current_wake_time: str  # "07:00"
    sleep_duration_hours: float
    goals: List[SleepGoal]
    work_schedule: str  # "9-17" o "shift" o "flexible"
    exercise_time: Optional[str] = None
    caffeine_cutoff: Optional[str] = None
    screen_time_before_bed: int = 60  # minutos
    stress_level: int = 5  # 1-10
    sleep_quality_rating: int = 6  # 1-10

@dataclass
class SleepRecommendation:
    category: str
    recommendation: str
    priority: int  # 1 = alta, 2 = media, 3 = baja
    timeframe: str
    expected_benefit: str