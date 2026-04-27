import pytest
from app.controllers.mini_venmo import MiniVenmo
from app.errors.exceptions import (
    UsernameException,
    UserAlreadyExistsException,
    CreditCardException,
)


@pytest.fixture
def venmo():
    return MiniVenmo()


def test_create_user_happy_path(venmo):
    u = venmo.create_user("Bobby", 5.0, "4111111111111111")
    assert u.username == "Bobby"
    assert u.balance == 5.0
    assert u.credit_card_number == "4111111111111111"


def test_create_user_duplicate_raises(venmo):
    venmo.create_user("Bobby", 5.0, "4111111111111111")
    with pytest.raises(UserAlreadyExistsException):
        venmo.create_user("Bobby", 1.0, "4111111111111111")


def test_create_user_invalid_username_raises(venmo):
    with pytest.raises(UsernameException):
        venmo.create_user("ab")


def test_create_user_invalid_card_raises(venmo):
    with pytest.raises(CreditCardException):
        venmo.create_user("Good1", 0.0, "0000000000000000")


def test_failed_creation_does_not_reserve_username(venmo):
    with pytest.raises(CreditCardException):
        venmo.create_user("Good1", 0.0, "0000000000000000")
    u = venmo.create_user("Good1", 0.0, "4111111111111111")
    assert u.username == "Good1"


def test_render_feed_prints_payment(venmo, capsys):
    bobby = venmo.create_user("Bobby", 5.0, "4111111111111111")
    carol = venmo.create_user("Carol", 10.0, "4242424242424242")
    bobby.pay(carol, 5.0, "Coffee")
    venmo.render_feed(bobby.retrieve_feed())
    assert "Bobby paid Carol $5.00 for Coffee" in capsys.readouterr().out


def test_render_feed_prints_friendship(venmo, capsys):
    bobby = venmo.create_user("Bobby", 5.0, "4111111111111111")
    carol = venmo.create_user("Carol", 10.0, "4242424242424242")
    bobby.add_friend(carol)
    venmo.render_feed(bobby.retrieve_feed())
    assert "Bobby and Carol are now friends" in capsys.readouterr().out
