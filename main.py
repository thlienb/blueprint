"""
Ứng dụng Flask chính.
- Đăng ký 2 Blueprint: auth (xác thực) và articles (bài viết).
- Minh họa namespacing: route thuộc mỗi Blueprint có prefix riêng.
"""
from flask import Flask, render_template, session, redirect, url_for
from auth import auth_bp       # import Blueprint 'auth'
from articles import articles_bp  # import Blueprint 'articles'
from search import search_bp
from flask import request
import pandas as pd
import os



def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'thlienb1209'  # cần cho flash/session
    # Đăng ký các blueprint
    app.register_blueprint(auth_bp)
    app.register_blueprint(articles_bp)
    app.register_blueprint(search_bp)

    @app.route('/', methods=['GET', 'POST'])
    def index():
        if 'ss_username'not in session:
            return redirect(url_for('auth.login'))

        username = session.get('ss_username')

        search_text = ""

        csv_path = os.path.join(app.root_path,'data','products.csv')
        df = pd.read_csv(csv_path)

        if request.method == 'POST':
            search_text = request.form.get('searchInput', '').strip()

            if search_text:
                df = df[df['name'].str.contains(search_text, case=False)|
                    df['category'].str.contains(search_text, case=False)
                ]
        table = df.to_html(
            classes='table table-bordered table-hover table-striped',
            index=False,
        )
        return render_template('index.html', username = username, search_text = search_text, table=table)
    return app

# Hỗ trợ chạy trực tiếp bằng python app.py
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)