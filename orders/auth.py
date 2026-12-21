"""Session handling: every request carries a signed token naming its user and tenant."""
import functools
import os

import jwt
from flask import abort, g, request


def login_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            abort(401)
        try:
            claims = jwt.decode(header[len("Bearer "):], os.environ["ORDERS_JWT_KEY"], algorithms=["HS256"])
            g.user_id, g.tenant_id = claims["sub"], claims["tenant_id"]
        except (jwt.InvalidTokenError, KeyError):
            abort(401)
        return view(*args, **kwargs)

    return wrapped
