class UsernameException(Exception):
    pass


class PaymentException(Exception):
    pass


class InsufficientFundsError(PaymentException):
    """Balance too low; signals pay() to fall back to card without exposing internals."""
    pass


class CreditCardException(Exception):
    pass


class UserAlreadyExistsException(Exception):
    pass


class FriendshipException(Exception):
    pass
