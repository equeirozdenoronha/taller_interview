"""
MiniVenmo! Imagine that your phone and wallet are trying to have a beautiful
baby. In order to make this happen, you must write a social payment app.
Implement a program that will feature users, credit cards, and payment feeds.
"""

"""
STEPS:
 

    1. Complete the `MiniVenmo.create_user()` method to allow our application to create new users.

    2. Complete the `User.pay()` method to allow users to pay each other. Consider the following: if user A is paying user B, user's A balance should be used if there's enough balance to cover the whole payment, if not, user's A credit card should be charged instead.

    3. Venmo has the Feed functionality, that shows the payments that users have been doing in the app. If Bobby paid Carol $5, and then Carol paid Bobby $15, it should look something like this
   

    Bobby paid Carol $5.00 for Coffee
    Carol paid Bobby $15.00 for Lunch

    Implement the `User.retrieve_feed()` and `MiniVenmo.render_feed()` methods so the MiniVenmo application can render the feed.

    4. Now users should be able to add friends. Implement the `User.add_friend()` method to allow users to add friends.
    5. Now modify the methods involved in rendering the feed to also show when user's added each other as friends.
"""

"""
IMPLEMENTATION NOTES:

This project uses template.py as its base. The original file is kept untouched as
a reference — all already-implemented methods (add_to_balance, add_credit_card,
pay_with_card, _is_valid_username, _is_valid_credit_card, _charge_credit_card, etc.)
were carried over as-is. Only the explicitly incomplete methods (marked TODO or pass)
were implemented.

Beyond fulfilling the five steps, the codebase was reorganised toward a
production-ready structure:

  - MVC layout: models/, controllers/, views/ with clear separation of concerns
  - errors/       — centralised exception hierarchy (no scattered raise strings)
  - constants/    — all user-facing strings in one place; no magic strings in logic
  - config/       — app settings (valid cards, regex patterns) isolated from business code
  - utils/        — reusable validators and a single logger factory (stdout, named loggers)
  - Thread safety — balance check + deduction are atomic via threading.Lock;
                    lock released before crediting target to prevent A<->B deadlock
  - Observer pattern — add_friend() dispatches a FriendEvent to both users' feeds
                       automatically; no manual wiring needed at the call site
  - Table-driven pytest suite covering happy paths and edge cases per module


This project can easily implemented using any Python Framework (Django/FastAPI), for purpose of the requirements was opted to implemented only on native python to keep the original file concise and aligned with the expected output. 
"""

"""
HOW TO RUN:

    # 1. Create and activate a virtual environment
    python -m venv .venv
    source .venv/bin/activate        # Linux / macOS / WSL
    .venv\Scripts\activate           # Windows

    # 2. Install dependencies
    pip install -r requirements.txt

    # 3. Run the demo (exercises all 5 steps, prints Bobby's feed)
    python main.py

    # 4. Run the test suite
    pytest

Expected demo output (logs go to stderr, feed output to stdout):
    Bobby paid Carol $5.00 for Coffee
    Carol paid Bobby $15.00 for Lunch
    Bobby and Carol are now friends
"""