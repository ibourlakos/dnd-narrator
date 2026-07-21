"""Idempotent dev seed data — safe to run standalone or as part of reset.py."""

from sqlalchemy import select
from sqlalchemy.orm import Session as OrmSession

from dnd_narrator.db.engine import SessionLocal
from dnd_narrator.db.models import Campaign, ChatMessage
from dnd_narrator.db.models import Session as GameSession
from dnd_narrator.db.models import User


def _get_or_create_user(db: OrmSession, username: str) -> User:
    user = db.scalar(select(User).where(User.username == username))
    if user is None:
        user = User(username=username)
        db.add(user)
        db.flush()
    return user


def _get_or_create_campaign(db: OrmSession, owner: User, name: str, setting_notes: str) -> Campaign:
    campaign = db.scalar(
        select(Campaign).where(Campaign.owner_id == owner.id, Campaign.name == name)
    )
    if campaign is None:
        campaign = Campaign(owner_id=owner.id, name=name, setting_notes=setting_notes)
        db.add(campaign)
        db.flush()
    return campaign


def _seed_session_with_messages(db: OrmSession, campaign: Campaign, messages: list[tuple[str, str]]) -> None:
    existing = db.scalar(select(GameSession).where(GameSession.campaign_id == campaign.id))
    if existing is not None:
        return  # campaign already has a session — assume already seeded
    game_session = GameSession(campaign_id=campaign.id)
    db.add(game_session)
    db.flush()
    for role, content in messages:
        db.add(ChatMessage(session_id=game_session.id, role=role, content=content))


def main() -> None:
    with SessionLocal() as db:
        alice = _get_or_create_user(db, "alice")
        bob = _get_or_create_user(db, "bob")

        lost_mine = _get_or_create_campaign(
            db, alice, "Lost Mine of Phandelver", "A quiet mining town hides a bigger secret."
        )
        _seed_session_with_messages(
            db,
            lost_mine,
            [
                ("dm", "You arrive at Phandalin as the sun sets over the hills."),
                ("user", "I look around the town square for the general store."),
                ("dm", "A weathered sign creaks in the wind: 'Barthen's Provisions'."),
                ("user", "I head inside and ask about recent trouble in town."),
            ],
        )

        curse_strahd = _get_or_create_campaign(
            db, alice, "Curse of Strahd", "A gothic horror campaign set in Barovia."
        )
        _seed_session_with_messages(
            db,
            curse_strahd,
            [
                ("dm", "Mist swallows the road behind you; there is no way back."),
                ("user", "I ready my weapon and press forward."),
                ("dm", "Ahead, wrought-iron gates bar the way into Barovia."),
                ("user", "I search the gate for a way to open it."),
                ("dm", "The gate creaks open on its own, as if inviting you in."),
                ("user", "I step through, uneasy."),
            ],
        )

        one_shot = _get_or_create_campaign(
            db, bob, "Tomb of Annihilation (one-shot)", "A deadly jungle expedition."
        )
        _seed_session_with_messages(
            db,
            one_shot,
            [
                ("dm", "The jungle canopy blocks out most of the midday sun."),
                ("user", "I check my map against the landmarks around us."),
                ("dm", "Your map matches nothing you can see. You may be lost."),
                ("user", "I call the party together to reassess."),
            ],
        )

        db.commit()


if __name__ == "__main__":
    main()
