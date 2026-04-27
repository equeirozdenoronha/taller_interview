import threading

from app.errors.exceptions import (
    UsernameException,
    PaymentException,
    InsufficientFundsError,
    CreditCardException,
    FriendshipException,
)
from app.constants.messages import (
    PAYMENT_SELF,
    PAYMENT_NON_POSITIVE,
    PAYMENT_NO_CARD,
    PAYMENT_INSUFFICIENT,
    CARD_DUPLICATE,
    CARD_INVALID,
    USERNAME_INVALID,
    FRIEND_SELF,
    FRIEND_DUPLICATE,
)
from app.utils.validators import is_valid_username, is_valid_credit_card
from app.utils.logger import get_logger
from app.models.payment import Payment
from app.models.events import PaymentEvent, FriendEvent

logger = get_logger(__name__)


class User:

    def __init__(self, username: str) -> None:
        if not is_valid_username(username):
            raise UsernameException(USERNAME_INVALID)

        self.username = username
        self.balance = 0.0
        self.credit_card_number = None
        self._friends: set = set()
        self._feed: list = []
        self._observers: list = []

        # Prevents TOCTOU race: balance check and deduction must be one atomic unit.
        self._balance_lock = threading.Lock()

        self._observers.append(self._feed.append)
        logger.info("user_created | username=%s", username)

    # ── Observer ──────────────────────────────────────────────────────────────

    def add_observer(self, callback) -> None:
        self._observers.append(callback)

    def _notify_observers(self, event) -> None:
        for callback in self._observers:
            callback(event)

    # ── Feed ──────────────────────────────────────────────────────────────────

    def retrieve_feed(self) -> list:
        return list(self._feed)

    # ── Friends ───────────────────────────────────────────────────────────────

    def add_friend(self, new_friend: "User") -> None:
        from app.models.events import FriendEvent

        if new_friend is self:
            raise FriendshipException(FRIEND_SELF)
        if new_friend in self._friends:
            raise FriendshipException(FRIEND_DUPLICATE)

        self._friends.add(new_friend)
        new_friend._friends.add(self)

        event = FriendEvent(self, new_friend)
        self._notify_observers(event)
        new_friend._notify_observers(event)

        logger.info("friendship_added | user1=%s user2=%s", self.username, new_friend.username)

    # ── Balance ───────────────────────────────────────────────────────────────

    def add_to_balance(self, amount: float) -> None:
        with self._balance_lock:
            self.balance += float(amount)

    def add_credit_card(self, credit_card_number: str) -> None:
        if self.credit_card_number is not None:
            raise CreditCardException(CARD_DUPLICATE)
        if not is_valid_credit_card(credit_card_number):
            raise CreditCardException(CARD_INVALID)
        self.credit_card_number = credit_card_number
        logger.info("credit_card_added | username=%s", self.username)

    # ── Payments ──────────────────────────────────────────────────────────────

    def pay(self, target: "User", amount: float, note: str) -> "Payment":
        amount = float(amount)

        if self is target:
            raise PaymentException(PAYMENT_SELF)
        if amount <= 0.0:
            raise PaymentException(PAYMENT_NON_POSITIVE)

        # No balance check here — reading balance outside the lock would be a TOCTOU race.
        # Attempt balance path; InsufficientFundsError is the clean signal to fall back.
        try:
            return self.pay_with_balance(target, amount, note)
        except InsufficientFundsError:
            return self.pay_with_card(target, amount, note)

    def pay_with_balance(self, target: "User", amount: float, note: str) -> "Payment":
        amount = float(amount)
        try:
            with self._balance_lock:
                if self.balance < amount:
                    raise InsufficientFundsError(PAYMENT_INSUFFICIENT)
                self.balance -= amount
            # Lock released before touching target — holds only self's lock at a time,
            # which prevents deadlock when two users pay each other simultaneously.
            payment = Payment(amount, self, target, note)
            target.add_to_balance(amount)
        except (PaymentException, InsufficientFundsError):
            raise
        else:
            event = PaymentEvent(payment)
            self._notify_observers(event)
            target._notify_observers(event)
            logger.info(
                "balance_payment | actor=%s target=%s amount=%.2f note=%s",
                self.username, target.username, amount, note,
            )
            return payment

    def pay_with_card(self, target: "User", amount: float, note: str) -> "Payment":
        amount = float(amount)
        try:
            if self.credit_card_number is None:
                raise PaymentException(PAYMENT_NO_CARD)
            self._charge_credit_card(self.credit_card_number)
            payment = Payment(amount, self, target, note)
            target.add_to_balance(amount)
        except PaymentException:
            raise
        else:
            event = PaymentEvent(payment)
            self._notify_observers(event)
            target._notify_observers(event)
            logger.info(
                "card_payment | actor=%s target=%s amount=%.2f note=%s",
                self.username, target.username, amount, note,
            )
            return payment

    # ── Private ───────────────────────────────────────────────────────────────

    def _charge_credit_card(self, credit_card_number: str) -> None:
        # Stub — replace with real card processor call
        pass

    def _is_valid_username(self, username: str) -> bool:
        return is_valid_username(username)

    def _is_valid_credit_card(self, credit_card_number: str) -> bool:
        return is_valid_credit_card(credit_card_number)

