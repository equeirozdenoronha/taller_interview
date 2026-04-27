import pytest
from app.models.user import User
from app.models.payment import Payment
from app.models.events import FeedEvent, PaymentEvent, FriendEvent


def _payment(amount=5.0, note="Coffee"):
    actor = User("Bobby")
    target = User("Carol")
    return Payment(amount, actor, target, note)


@pytest.mark.parametrize("amount,note,expected", [
    (5.0,  "Coffee", "Bobby paid Carol $5.00 for Coffee"),
    (15.0, "Lunch",  "Bobby paid Carol $15.00 for Lunch"),
])
def test_payment_event_render(amount, note, expected):
    assert PaymentEvent(_payment(amount, note)).render() == expected


def test_friend_event_render():
    u1, u2 = User("Bobby"), User("Carol")
    assert FriendEvent(u1, u2).render() == "Bobby and Carol are now friends"


def test_feed_event_base_render_raises():
    with pytest.raises(NotImplementedError):
        FeedEvent().render()


def test_events_have_unique_ids():
    p = _payment()
    assert PaymentEvent(p).id != PaymentEvent(p).id
