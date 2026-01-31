# my_flask_app/auth/__init__.py
"""
Gói 'auth' chứa Blueprint xử lý tính năng xác thực.
Blueprint cung cấp không gian tên (namespace) riêng cho route: /auth/...
"""

from flask import Blueprint
#khoi tao Blueprint 'auth' voi url_prefix de name spacing
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
# nap cac view de gan route vao blueprint
from . import views