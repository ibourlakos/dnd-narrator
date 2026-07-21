from sqlalchemy import inspect, select
from sqlalchemy.exc import IntegrityError

from dnd_narrator.db.models import Campaign, ChatMessage
from dnd_narrator.db.models import Session as GameSession
from dnd_narrator.db.models import User


def _make_user(db_session, username="dm-fan"):
    user = User(username=username)
    db_session.add(user)
    db_session.flush()
    return user


def _make_campaign(db_session, owner):
    campaign = Campaign(owner_id=owner.id, name="Lost Mine", setting_notes="A quiet village.")
    db_session.add(campaign)
    db_session.flush()
    return campaign


def _make_session(db_session, campaign):
    game_session = GameSession(campaign_id=campaign.id)
    db_session.add(game_session)
    db_session.flush()
    return game_session


def test_username_uniqueness_enforced(db_session):
    _make_user(db_session, username="dupe")
    db_session.add(User(username="dupe"))
    try:
        db_session.flush()
        assert False, "expected IntegrityError on duplicate username"
    except IntegrityError:
        db_session.rollback()


def test_campaign_requires_owning_user(db_session):
    db_session.add(Campaign(owner_id=None, name="Orphan Campaign"))
    try:
        db_session.flush()
        assert False, "expected IntegrityError for missing owner_id"
    except IntegrityError:
        db_session.rollback()


def test_session_requires_campaign(db_session):
    db_session.add(GameSession(campaign_id=None))
    try:
        db_session.flush()
        assert False, "expected IntegrityError for missing campaign_id"
    except IntegrityError:
        db_session.rollback()


def test_chat_message_role_check_constraint_rejects_invalid_role(db_session):
    user = _make_user(db_session)
    campaign = _make_campaign(db_session, user)
    game_session = _make_session(db_session, campaign)

    db_session.add(
        ChatMessage(session_id=game_session.id, role="wizard", content="I cast fireball")
    )
    try:
        db_session.flush()
        assert False, "expected IntegrityError for invalid role"
    except IntegrityError:
        db_session.rollback()


def test_chat_messages_ordered_by_seq_not_created_at(db_session):
    user = _make_user(db_session)
    campaign = _make_campaign(db_session, user)
    game_session = _make_session(db_session, campaign)

    expected_order = ["intro", "player-1", "dm-1", "player-2"]
    for content in expected_order:
        db_session.add(
            ChatMessage(
                session_id=game_session.id,
                role="dm" if "dm" in content else "user",
                content=content,
            )
        )
    db_session.flush()

    rows = db_session.scalars(
        select(ChatMessage)
        .where(ChatMessage.session_id == game_session.id)
        .order_by(ChatMessage.seq)
    ).all()

    assert [row.content for row in rows] == expected_order


def test_deleting_user_cascades_to_campaigns_sessions_and_messages(db_session):
    user = _make_user(db_session)
    campaign = _make_campaign(db_session, user)
    game_session = _make_session(db_session, campaign)
    db_session.add(ChatMessage(session_id=game_session.id, role="user", content="hello"))
    db_session.flush()

    db_session.delete(user)
    db_session.flush()

    assert db_session.scalar(select(Campaign).where(Campaign.owner_id == user.id)) is None
    assert (
        db_session.scalar(select(GameSession).where(GameSession.campaign_id == campaign.id))
        is None
    )
    assert (
        db_session.scalar(select(ChatMessage).where(ChatMessage.session_id == game_session.id))
        is None
    )


def test_users_table_has_no_credential_columns(engine):
    columns = {col["name"] for col in inspect(engine).get_columns("users")}
    credential_like = {"password", "password_hash", "hashed_password", "secret", "token"}
    assert columns.isdisjoint(credential_like)
