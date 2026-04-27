import re

# Accepted test card numbers — production: delegate to a card processor (Stripe, Braintree, etc.)
VALID_CREDIT_CARDS: frozenset = frozenset({
    "4111111111111111",
    "4242424242424242",
})

USERNAME_PATTERN: re.Pattern = re.compile(r'^[A-Za-z0-9_\-]{4,15}$')
