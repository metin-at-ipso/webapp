from app import app
from tools.htmltools import h1, h2, div, p, ul
from flask import render_template, flash, redirect, url_for
from app.loginform import LoginForm

@app.route('/')
@app.route('/index')
def index():
    user = {'username': 'Metin'}
    posts = [
        {'author': {'username': 'Paul'},
         'body': 'Schoner Abend hier in Zürich!'
        },
        {'author': {'username': 'Susanne'},
         'body': 'Der Unterricht war heute mal gut!'
        }
    ]
    return render_template('index.html', title='Home', user=user, posts=posts)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash("Login requested for user {}, remember_me={}".format(
            form.username.data, form.remember_me.data))
        return redirect(url_for('index'))
    return render_template('login.html', title='Sign In', form=form)