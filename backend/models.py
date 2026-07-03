from sqlmodel import SQLModel, Field
from datetime import date
from typing import Optional
from enum import Enum


class Attribute(str, Enum):
    HP = "HP"
    MP = "MP"
    STR = "STR"
    VIT = "VIT"
    AGI = "AGI"
    INT = "INT"
    CHA = "CHA"
    LUK = "LUK"


# --- Quest / attribute engine (daily life categories) ---
class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    flavor_name: str


class Quest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    category_id: int = Field(foreign_key="category.id")
    name: str
    description: str
    attribute: Optional[Attribute] = None
    points: int = 0
    is_variable: bool = False
    is_coins: bool = False
    frequency: str = "daily"


class QuestLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    quest_id: int = Field(foreign_key="quest.id")
    log_date: date
    value: int
    notes: Optional[str] = None


class Player(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    level: int = 1
    total_xp: int = 0
    HP: int = 0
    MP: int = 0
    STR: int = 0
    VIT: int = 0
    AGI: int = 0
    INT: int = 0
    CHA: int = 0
    LUK: int = 0
    coins: int = 0


# --- Skill areas (sports/disciplines) ---
class SkillArea(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str


class SubSkill(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    skill_area_id: int = Field(foreign_key="skillarea.id")
    name: str
    xp: int = 0
    level: int = 1


class SkillLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sub_skill_id: int = Field(foreign_key="subskill.id")
    log_date: date
    xp_earned: int
    notes: Optional[str] = None


# --- 5-year goals broken into milestones ---
class Goal(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    target_date: date
    skill_area_id: Optional[int] = Field(default=None, foreign_key="skillarea.id")
    description: Optional[str] = None


class Milestone(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    goal_id: int = Field(foreign_key="goal.id")
    title: str
    target_date: date
    completed: bool = False
    xp_reward: int = 100
