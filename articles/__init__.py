"""
__init.py
Gói 'articles' chứa Blueprint quản lý bài viết.
Các route có prefix /articles để tách biệt với phần khác của ứng dụng.
"""

from flask import Blueprint

articles_bp = Blueprint('articles', __name__, url_prefix='/articles')

from . import views