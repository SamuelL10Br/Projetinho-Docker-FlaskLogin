from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import db, login_manager
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, login_required, logout_user

bp = Blueprint('routes', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@bp.route('/')
@login_required
def home():
    return render_template('home.html')

@bp.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        u = User.query.filter_by(email=email).first()
        if u and check_password_hash(u.password_hash, password):
            login_user(u)
            return redirect(url_for('routes.home'))
        flash('Credenciais inválidas', 'error')
    return render_template('login.html')

@bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        if not email or not password:
            flash('Preencha email e senha', 'error')
            return render_template('register.html')
        # Já existe?
        if User.query.filter_by(email=email).first():
            flash('Email já cadastrado', 'error')
            return render_template('register.html')
        db.session.add(User(
            email=email,
            password_hash=generate_password_hash(password)
        ))
        db.session.commit()
        flash('Cadastro realizado! Faça login.', 'success')
        return redirect(url_for('routes.login'))
    return render_template('register.html')

@bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('routes.login'))
