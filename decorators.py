from functools import wraps
from flask import abort
from flask_login import current_user
from moj.models import Joke


def admin_required(f):
    """
    A decorator to restrict access to admin users.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):

        if current_user.role != 'admin':
            abort(403)

        # If the check passes, run the original route function
        return f(*args, **kwargs)
    return decorated_function


def author_required(param="joke_id"):
    """
    A decorator that ensures the current user is the author
    of the Joke.
    """

    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):

            joke_id = kwargs.get(param)
            if joke_id is None:
                abort(400)  # missing route

            joke = Joke.query.get_or_404(joke_id)
            if joke.author != current_user:
                abort(403)

            return f(*args, **kwargs)
        return wrapper
    return decorator
