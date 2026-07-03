from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from typing import List, Optional
from datetime import date
import httpx

from database import init_db, get_session
from models import (
    Category, Quest, QuestLog, Player,
    SkillArea, SubSkill, SkillLog, Goal, Milestone, Attribute,
)
from leveling import xp_to_level

app = FastAPI(title="Shadow Log API")

# Allow localhost + any LAN device (phone on same WiFi) during dev.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1|192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+):5173",
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


# --- Player ---
@app.get("/player", response_model=Player)
def get_player(session: Session = Depends(get_session)):
    player = session.exec(select(Player)).first()
    if not player:
        player = Player(name="Chandan")
        session.add(player)
        session.commit()
        session.refresh(player)
    return player


# --- Categories & Quests ---
@app.get("/categories", response_model=List[Category])
def list_categories(session: Session = Depends(get_session)):
    return session.exec(select(Category)).all()


@app.get("/quests", response_model=List[Quest])
def list_quests(session: Session = Depends(get_session)):
    return session.exec(select(Quest)).all()


@app.post("/quest-logs")
def log_quest(
    quest_id: int,
    log_date: date,
    amount: Optional[int] = None,
    notes: Optional[str] = None,
    session: Session = Depends(get_session),
):
    quest = session.get(Quest, quest_id)
    player = session.exec(select(Player)).first()

    awarded = amount if quest.is_variable else quest.points

    entry = QuestLog(quest_id=quest_id, log_date=log_date, value=awarded, notes=notes)
    session.add(entry)

    if quest.is_coins:
        player.coins += awarded
    elif quest.attribute:
        current = getattr(player, quest.attribute.value)
        setattr(player, quest.attribute.value, current + awarded)

    player.total_xp += awarded
    player.level = xp_to_level(player.total_xp)
    session.add(player)
    session.commit()
    return {"ok": True, "player_level": player.level, "coins": player.coins}


# --- Skill areas ---
@app.get("/skill-areas", response_model=List[SkillArea])
def list_skill_areas(session: Session = Depends(get_session)):
    return session.exec(select(SkillArea)).all()


@app.get("/sub-skills", response_model=List[SubSkill])
def list_sub_skills(session: Session = Depends(get_session)):
    return session.exec(select(SubSkill)).all()


@app.post("/skill-logs")
def log_skill(entry: SkillLog, session: Session = Depends(get_session)):
    session.add(entry)
    sub_skill = session.get(SubSkill, entry.sub_skill_id)
    sub_skill.xp += entry.xp_earned
    sub_skill.level = xp_to_level(sub_skill.xp)
    session.add(sub_skill)
    session.commit()
    return {"ok": True, "sub_skill_new_level": sub_skill.level}


# --- Goals & Milestones ---
@app.post("/goals", response_model=Goal)
def create_goal(goal: Goal, session: Session = Depends(get_session)):
    session.add(goal)
    session.commit()
    session.refresh(goal)
    return goal


@app.get("/goals", response_model=List[Goal])
def list_goals(session: Session = Depends(get_session)):
    return session.exec(select(Goal)).all()


@app.post("/milestones", response_model=Milestone)
def create_milestone(m: Milestone, session: Session = Depends(get_session)):
    session.add(m)
    session.commit()
    session.refresh(m)
    return m


@app.post("/milestones/{milestone_id}/complete")
def complete_milestone(milestone_id: int, session: Session = Depends(get_session)):
    m = session.get(Milestone, milestone_id)
    m.completed = True
    if m.goal_id:
        goal = session.get(Goal, m.goal_id)
        if goal.skill_area_id:
            subs = session.exec(
                select(SubSkill).where(SubSkill.skill_area_id == goal.skill_area_id)
            ).all()
            for s in subs:
                s.xp += m.xp_reward // max(len(subs), 1)
                s.level = xp_to_level(s.xp)
                session.add(s)
    session.add(m)
    session.commit()
    return {"ok": True}


# --- External API: exercise suggestions (Workout skill area) ---
@app.get("/exercises")
async def get_exercises(muscle: Optional[str] = None):
    async with httpx.AsyncClient() as client:
        params = {"language": 2, "limit": 20}
        if muscle:
            params["muscles"] = muscle
        resp = await client.get("https://wger.de/api/v2/exercise/", params=params)
        return resp.json()
