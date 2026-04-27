PAYMENT_SELF = "User cannot pay themselves."
PAYMENT_NON_POSITIVE = "Amount must be a positive number."
PAYMENT_NO_CARD = "Must have a credit card to make a payment."
PAYMENT_INSUFFICIENT = "Insufficient balance and no credit card on file."

CARD_DUPLICATE = "Only one credit card per user!"
CARD_INVALID = "Invalid credit card number."

USERNAME_INVALID = "Username not valid."

# NOTE: simple dict check here — production should enforce uniqueness at the DB layer.
USER_ALREADY_EXISTS = "Username '{username}' is already taken."

FRIEND_SELF = "User cannot add themselves as a friend."
FRIEND_DUPLICATE = "Users are already friends."

FEED_PAYMENT = "{actor} paid {target} ${amount:.2f} for {note}"
FEED_FRIEND = "{user1} and {user2} are now friends"
