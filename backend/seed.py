from sqlmodel import Session, select
from database import engine, init_db
from models import Category, Quest, Attribute, Player, SkillArea, SubSkill

init_db()

with Session(engine) as session:
    if session.exec(select(Player)).first():
        print("Already seeded — delete shadow_log.db to re-seed.")
        raise SystemExit

    session.add(Player(name="Chandan"))

    categories_and_quests = {
        ("Strength & Vitality", "Strength & Vitality (Health & Fitness)"): [
            ("Early Awakening", "Out of bed before your designated alarm time.", Attribute.STR, 1, False, "daily"),
            ("The Iron Dungeon", "Complete a gym session (Target: 3x or 5x per week).", Attribute.VIT, 3, False, "daily"),
            ("Clean Fuel", "Eat a home-cooked, macro-friendly meal.", Attribute.VIT, 2, False, "daily"),
            ("Elixir of Life", "Consume 3+ liters of water daily.", Attribute.VIT, 1, False, "daily"),
            ("Shadow Step", "Log 7,000+ daily steps.", Attribute.STR, 1, False, "daily"),
            ("Rejuvenation Sleep", "Secure 7-8 hours of high-quality sleep.", Attribute.HP, 5, False, "daily"),
        ],
        ("Inventory & Gold", "Inventory & Gold (Money)"): [
            ("Daily Loot", "Earn your base daily active income.", None, 0, True, "daily"),
            ("Vault Deposit", "Transfer money into Savings/Investments on payday.", Attribute.AGI, 2, False, "daily"),
            ("Tax Evaded", "Keep daily expenses below your strict budget threshold.", Attribute.INT, 1, False, "daily"),
            ("Boss Raid Goal", "Hit a specific monthly financial milestone.", None, 0, True, "monthly"),
        ],
        ("Guild Alliance", "Guild Alliance (Relationships & Social Life)"): [
            ("Guild Check-in", "Initiate a text or call to a close friend or family member.", Attribute.CHA, 1, False, "daily"),
            ("Co-Op Raid", "Spend intentional, face-to-face time with loved ones.", Attribute.CHA, 3, False, "daily"),
            ("Networking Tavern", "Attend a social event, meet someone new, or practice active listening.", Attribute.CHA, 2, False, "daily"),
        ],
        ("Mana Control", "Mana Control (Mental Health)"): [
            ("Meditation Shield", "Complete 10 minutes of breathwork or mindfulness.", Attribute.MP, 2, False, "daily"),
            ("Journal Log", "Write down thoughts, clear mental clutter, or list three gratitudes.", Attribute.INT, 1, False, "daily"),
            ("Digital Detox", "Put away all screens 1 hour before sleep.", Attribute.MP, 2, False, "daily"),
        ],
        ("Intelligence & Wisdom", "Intelligence & Wisdom (Personal Growth & Skills)"): [
            ("Skill Book Reading", "Read 10+ pages of a non-fiction book.", Attribute.INT, 2, False, "daily"),
            ("Class Upgrading", "Dedicate 30+ minutes to studying a high-value skill or course.", Attribute.INT, 3, False, "daily"),
            ("Daily Review", "Plan tomorrow's quest list before going to bed.", Attribute.INT, 1, False, "daily"),
        ],
        ("Inventory Expansion", "Inventory Expansion (Fun, Hobbies & Fulfillment)"): [
            ("Side Quest", "Spend 30 minutes on a hobby purely for enjoyment.", Attribute.LUK, 2, False, "daily"),
            ("Dungeon Exploration", "Try a completely new experience or visit a new place.", Attribute.LUK, 3, False, "daily"),
            ("Unwind Time", "Intentionally relax without feeling guilty about productivity.", Attribute.HP, 10, False, "daily"),
        ],
    }

    for (name, flavor), quests in categories_and_quests.items():
        cat = Category(name=name, flavor_name=flavor)
        session.add(cat)
        session.commit()
        session.refresh(cat)
        for q_name, desc, attr, points, is_variable, freq in quests:
            session.add(Quest(
                category_id=cat.id, name=q_name, description=desc,
                attribute=attr, points=points,
                is_variable=is_variable, is_coins=is_variable, frequency=freq,
            ))
    session.commit()

    areas = {
        "Cricket": ["Batting", "Bowling", "Fielding", "Cardio"],
        "Workout": ["Strength", "Endurance", "Flexibility"],
    }
    for area_name, subs in areas.items():
        area = SkillArea(name=area_name)
        session.add(area)
        session.commit()
        session.refresh(area)
        for s in subs:
            session.add(SubSkill(skill_area_id=area.id, name=s))
    session.commit()

print("Seeded Shadow Log.")
