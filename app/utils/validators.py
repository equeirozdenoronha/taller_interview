from app.config.settings import VALID_CREDIT_CARDS, USERNAME_PATTERN


def is_valid_username(username: str) -> bool:
    return bool(USERNAME_PATTERN.match(username))


def is_valid_credit_card(card_number: str) -> bool:
    return card_number in VALID_CREDIT_CARDS
