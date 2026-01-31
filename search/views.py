from flask import render_template, request, session, redirect, url_for
import pandas as pd
import os
from . import search_bp

@search_bp.route('/search', methods=['GET', 'POST'])
def search():
    if 'ss_username' not in session:
        return redirect(url_for('auth.login'))

    search_text = ""
    csv_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        'data',
        'gradedata.csv'
    )

    df = pd.read_csv(csv_path)

    if request.method == 'POST':
        search_text = request.form.get('searchInput', '').strip()

        if search_text:
            df = df[
                (df['fname'] == search_text) |
                (df['lname'] == search_text)
            ]

    table = df.to_html(
        classes='table table-bordered',
        index=False
    )

    return render_template(
        'search.html',
        search_text=search_text,
        table=table
    )