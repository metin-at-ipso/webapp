
$ uv run main.py

# nicht unbedingt nötig wenn Konventionen eingehalten werden
$ set FLASK_APP=main.py

$ uv run flask run

routes
    multiple routes files
    __init__.py, letzte Zeile
        from app import routes, routes_ninja

HTML als String

Ninja2-Templates
    Directory naming rules "templates" and "static"

    Variable or statement
    decision-Statement
        if
    loop-Statement
        for

config.py - Application Configuration
    import os

    class Config(object):
        SECRET_KEY = os.environ.get('SECRET_KEY') or 'erraets~Du~nie'

    __init__.py
    from flask import Flask
    *from config import Config*

    app = Flask(__name__)
    *app.config.from_object(Config)*

    from app import routes, routes_ninja

Login form
    FlaskForm
    wtforms: StringField, PasswordField, BooleanField, SubmitField
    wtforms.validators: DataRequired

Git/GitHub

Create empty remote repository on GitHub
https://github.com/Metin1867/webapp.git

Quick setup — if you’ve done this kind of thing before
or	
https://github.com/Metin1867/webapp.git
Get started by creating a new file or uploading an existing file. We recommend every repository include a README, LICENSE, and .gitignore.

…or create a new repository on the command line
echo "# webapp" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M master
git remote add origin https://github.com/Metin1867/webapp.git
git push -u origin master
…or push an existing repository from the command line
git remote add origin https://github.com/Metin1867/webapp.git
git branch -M master
git push -u origin master


C:\Dev\workspace\ifa\DBWE\webapp>git add .gitignore
warning: LF will be replaced by CRLF in .gitignore.
The file will have its original line endings in your working directory

https://github.com/orgs/community/discussions/66838
Configure Git to handle line endings correctly for your operating system by setting the core.autocrlf configuration option.
For Windows:
git config --global core.autocrlf true
For macOS/Linux:
git config --global core.autocrlf input
The "true" setting instructs Git to convert line endings to CRLF when checking out files and to LF when committing files.
In contrast, the "input" setting directs Git to convert line endings to LF during commits while preserving them as is during checkouts.




C:\Dev\workspace\ifa\DBWE\webapp>git config --global core.autocrlf true