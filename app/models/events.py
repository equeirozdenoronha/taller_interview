import uuid
from datetime import datetime, timezone

from app.constants.messages import FEED_PAYMENT, FEED_FRIEND


class FeedEvent:
    """Base event — every feed entry knows how to render itself (Open/Closed principle)."""

    def __init__(self) -> None:
        self.id = str(uuid.uuid4())
        self.timestamp: datetime = datetime.now(timezone.utc)

    def render(self) -> str:
        raise NotImplementedError


class PaymentEvent(FeedEvent):

    def __init__(self, payment) -> None:
        super().__init__()
        self.payment = payment

    def render(self) -> str:
        p = self.payment
        return FEED_PAYMENT.format(
            actor=p.actor.username,
            target=p.target.username,
            amount=p.amount,
            note=p.note,
        )


class FriendEvent(FeedEvent):

    def __init__(self, user1, user2) -> None:
        super().__init__()
        self.user1 = user1
        self.user2 = user2

    def render(self) -> str:
        return FEED_FRIEND.format(
            user1=self.user1.username,
            user2=self.user2.username,
        )
