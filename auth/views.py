"""
Các view cho chức năng xác thực người dùng.
- /auth/login (GET/POST): minh họa form đăng nhập và flash message.
"""

from flask import render_template, request, redirect, url_for, flash, session
from . import auth_bp


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # GET: hiển thị form; POST: kiểm tra đơn giản và flash thông báo
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        session['ss_username'] = username
        session['ss_password'] = password
        # if username == 'admin' and password == 'password':
        #     flash('Đăng nhập thành công! Chào, admin.', 'success')
        #     return redirect(url_for('index'))
        # flash('Sai tên đăng nhập hoặc mật khẩu.', 'danger')
        return redirect(url_for('index'))
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('ss_username', None)
    session.pop('ss_password', None)
    return redirect(url_for('index'))

@auth_bp.route('/profile')
def profile():
    if 'ss_username' not in session:
        return redirect(url_for('auth.login'))

    username = session.get('ss_username')
    return render_template('profile.html', username=username)