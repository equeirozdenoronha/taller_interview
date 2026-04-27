from app.models.user import User
from app.errors.exceptions import UserAlreadyExistsException
from app.constants.messages import USER_ALREADY_EXISTS
from app.views.feed_renderer import FeedRenderer
from app.utils.logger import get_logger

logger = get_logger(__name__)


class MiniVenmo:

    def __init__(self) -> None:
        # Simple dict for O(1) lookup. Production: DB unique index on username column.
        self._users: dict = {}
        self._renderer = FeedRenderer()

    def create_user(
        self,
        username: str,
        balance: float = 0.0,
        credit_card_number: str = None,
    ) -> User:
        if username in self._users:
            raise UserAlreadyExistsException(
                USER_ALREADY_EXISTS.format(username=username)
            )

        try:
            user = User(username=username)

            if balance > 0.0:
                user.add_to_balance(balance)

            if credit_card_number:
                user.add_credit_card(credit_card_number)

        except Exception:
            raise
        else:
            self._users[username] = user
            logger.info("user_registered | username=%s", username)
            return user

    def render_feed(self, feed: list) -> None:
        self._renderer.render(feed)

    @classmethod
    def run(cls) -> None:
        venmo = cls()

        bobby = venmo.create_user("Bobby", 5.00, "4111111111111111")
        carol = venmo.create_user("Carol", 10.00, "4242424242424242")

        try:
            bobby.pay(carol, 5.00, "Coffee")
            carol.pay(bobby, 15.00, "Lunch")
        except Exception as e:
            logger.error("payment_error | %s", e)

        bobby.add_friend(carol)

        feed = bobby.retrieve_feed()
        venmo.render_feed(feed)
