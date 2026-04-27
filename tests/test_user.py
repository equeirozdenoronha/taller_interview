import pytest
from app.models.user import User
from app.errors.exceptions import (
    UsernameException,
    PaymentException,
    InsufficientFundsError,
    CreditCardException,
    FriendshipException,
)


def make_user(username="Bobby", balance=10.0, card="4111111111111111"):
    u = User(username)
    u.add_to_balance(balance)
    if card:
        u.add_credit_card(card)
    return u


# ── Username ──────────────────────────────────────────────────────────────────

def test_invalid_username_raises():
    with pytest.raises(UsernameException):
        User("ab")


def test_valid_user_defaults():
    u = User("Bobby")
    assert u.balance == 0.0
    assert u.credit_card_number is None


# ── Credit card ───────────────────────────────────────────────────────────────

def test_add_invalid_card_raises():
    u = User("Bobby")
    with pytest.raises(CreditCardException):
        u.add_credit_card("0000000000000000")


def test_add_second_card_raises():
    u = make_user()
    with pytest.raises(CreditCardException):
        u.add_credit_card("4242424242424242")


# ── pay ───────────────────────────────────────────────────────────────────────

def test_pay_uses_balance_first():
    actor = make_user("Bobby", balance=10.0)
    target = make_user("Carol", balance=0.0, card="4242424242424242")
    actor.pay(target, 5.0, "Coffee")
    assert actor.balance == 5.0
    assert target.balance == 5.0


def test_pay_falls_back_to_card_when_balance_low():
    actor = make_user("Bobby", balance=1.0)
    target = make_user("Carol", balance=0.0, card="4242424242424242")
    actor.pay(target, 10.0, "Dinner")
    assert actor.balance == 1.0  # untouched; card was charged


def test_pay_raises_when_no_balance_no_card():
    actor = User("Broke")
    target = make_user("Carol", balance=0.0, card="4242424242424242")
    with pytest.raises(PaymentException):
        actor.pay(target, 5.0, "Oops")


def test_pay_self_raises():
    u = make_user()
    with pytest.raises(PaymentException):
        u.pay(u, 1.0, "self")


@pytest.mark.parametrize("amount", [0.0, -1.0])
def test_pay_non_positive_raises(amount):
    actor = make_user("Bobby")
    target = make_user("Carol", card="4242424242424242")
    with pytest.raises(PaymentException):
        actor.pay(target, amount, "bad")


def test_pay_with_balance_insufficient_raises():
    actor = make_user("Bobby", balance=1.0, card=None)
    target = make_user("Carol", card="4242424242424242")
    with pytest.raises((PaymentException, InsufficientFundsError)):
        actor.pay_with_balance(target, 999.0, "too much")


def test_pay_with_card_no_card_raises():
    actor = User("Broke")
    target = make_user("Carol", card="4242424242424242")
    with pytest.raises(PaymentException):
        actor.pay_with_card(target, 1.0, "no card")


# ── retrieve_feed ─────────────────────────────────────────────────────────────

def test_feed_receives_events_and_returns_copy():
    bobby = make_user("Bobby")
    carol = make_user("Carol", card="4242424242424242")
    bobby.pay(carol, 5.0, "Coffee")
    feed = bobby.retrieve_feed()
    assert len(feed) == 1
    feed.clear()
    assert len(bobby.retrieve_feed()) == 1  # internal list unaffected


# ── add_friend ────────────────────────────────────────────────────────────────

def test_add_friend_is_bidirectional():
    bobby = make_user("Bobby")
    carol = make_user("Carol", card="4242424242424242")
    bobby.add_friend(carol)
    assert carol in bobby._friends
    assert bobby in carol._friends


def test_add_self_raises():
    u = make_user()
    with pytest.raises(FriendshipException):
        u.add_friend(u)


def test_add_duplicate_friend_raises():
    bobby = make_user("Bobby")
    carol = make_user("Carol", card="4242424242424242")
    bobby.add_friend(carol)
    with pytest.raises(FriendshipException):
        bobby.add_friend(carol)


def test_friend_event_appears_in_both_feeds():
    bobby = make_user("Bobby")
    carol = make_user("Carol", card="4242424242424242")
    bobby.add_friend(carol)
    assert "friends" in bobby.retrieve_feed()[0].render()
    assert "friends" in carol.retrieve_feed()[0].render()


def test_full_feed_order():
    bobby = make_user("Bobby")
    carol = make_user("Carol", card="4242424242424242")
    bobby.pay(carol, 5.0, "Coffee")
    carol.pay(bobby, 15.0, "Lunch")
    bobby.add_friend(carol)
    feed = bobby.retrieve_feed()
    assert len(feed) == 3
    assert "paid" in feed[0].render()
    assert "paid" in feed[1].render()
    assert "friends" in feed[2].render()
