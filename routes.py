import os

import requests

from moj import app, db
from flask import render_template, redirect, url_for, request, flash, abort, jsonify
from flask_login import login_user, logout_user, current_user, login_required
from moj.models import User, Joke, Rating, UserAction
from moj.forms import (
    LoginForm,
    RegistrationForm,
    ChangePasswordForm,
    JokeForm,
    AdminJokeForm,
    AdminUserForm,
    RatingForm,
)
from moj.decorators import admin_required, author_required


@app.route('/')
@app.route('/index')
@login_required
def index():
    """Renders the main index.html page with a feed of jokes."""
    jokes_list = Joke.query.order_by(Joke.timestamp.desc()).all()
    return render_template('index.html', title='Home', jokes=jokes_list)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user, remember=form.remember_me.data)
        return redirect(url_for('index'))
    return render_template('login.html', title='Sign In', form=form)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)


@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route('/staff_lounge')
@login_required
def staff_lounge():
    return f"Welcome to the staff lounge, {current_user.username}!"


@app.route('/admin_panel')
@login_required
@admin_required
def admin_panel():
    # Original code
    users = User.query.order_by(User.username).all()
    jokes = Joke.query.order_by(Joke.timestamp.desc()).all()
    # New: fetch admin actions
    admin_types = [
        UserAction.ADMIN_EDIT_JOKE,
        UserAction.ADMIN_EDIT_USER
    ]
    actions = UserAction.query.filter(
        UserAction.action_type.in_(admin_types)
    ).order_by(UserAction.timestamp.desc()).all()
    return render_template(
        'admin_panel.html',
        title='Admin Panel',
        users=users,
        jokes=jokes,
        actions=actions
    )


@app.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    form = ChangePasswordForm()
    if form.validate_on_submit():
        if current_user.check_password(form.old_password.data):
            current_user.set_password(form.new_password.data)
            db.session.commit()
            flash('Successfully changed password!')
            return redirect(url_for('index'))
        else:
            flash('Old password is incorrect.', 'error')
    return render_template('change_password.html', form=form)


'''
There may be potential future conflicts with this route if
the professor continues to use create_joke() as the method name.
I am hoping that changing this back to submit_joke makes it work again.
'''


@app.route('/submit_joke', methods=['GET', 'POST'])
@login_required
def submit_joke():
    form = JokeForm()
    if form.validate_on_submit():
        # 1. Call the AI Service
        ai_url = app.config['AI_SERVICE_URL']

        # 1. Initialize variables with safe defaults (None)
        ai_rating = None
        ai_score = None

        try:
            # Send the joke text to the AI
            response = requests.post(
                f"{ai_url}/rate_joke",
                json={'body': form.body.data},
                timeout=2  # Don't hang forever!
            )
            if response.status_code == 200:
                ai_data = response.json()
                ai_rating = ai_data.get('rating')
                ai_score = ai_data.get('score')

        except requests.exceptions.RequestException:
            flash("AI Service invalid or down.", "warning")

        # 3. Standard Save Logic (Unchanged)
        joke = Joke(
            body=form.body.data,
            author=current_user,
            ai_rating=ai_rating,
            ai_score=ai_score
        )
        db.session.add(joke)
        # Added this stuff back in from a prior commit.
        # The professor didn't review his AI code so he didn't
        # notice that the AI removed it and only left a comment here.
        db.session.commit()
        flash('Your joke has been submitted!')
        return redirect(url_for('index'))
    return render_template('submit_joke.html', title='Submit Joke', form=form)


@app.route('/profile/<username>')
@login_required
def profile(username):
    """Shows a user's profile page with their jokes."""
    user = User.query.filter_by(username=username).first_or_404()
    jokes = Joke.query.filter_by(author=user).order_by(Joke.timestamp.desc()).all()
    return render_template('profile.html', user=user, jokes=jokes)


@app.route('/my_activity')
@login_required
def my_activity():
    """Shows the current user's activity log."""
    actions = UserAction.query.filter_by(
        user=current_user
    ).order_by(UserAction.timestamp.desc()).all()
    return render_template(
        'my_activity.html',
        title='My Activity',
        actions=actions
    )


@app.route('/edit_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
@author_required()
def edit_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    form = JokeForm()
    if form.validate_on_submit():
        joke.body = form.body.data
        db.session.commit()
        flash('Your joke has been updated!')
        return redirect(url_for('profile', username=current_user.username))
    elif request.method == 'GET':
        form.body.data = joke.body
    return render_template('edit_joke.html', title='Edit Joke', form=form)


@app.route('/delete_joke/<int:joke_id>', methods=['POST'])
@login_required
@author_required()
def delete_joke(joke_id):
    """Allows a user to delete their own joke."""
    joke = Joke.query.get_or_404(joke_id)
    db.session.delete(joke)
    db.session.commit()
    flash('Joke deleted.')
    return redirect(url_for('profile', username=current_user.username))


@app.route('/admin/edit_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_edit_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    form = AdminJokeForm()
    if form.validate_on_submit():
        # 1. Perform the action
        joke.body = form.body.data
        # 2. Logging
        new_action = UserAction(
            user=current_user,
            action_type=UserAction.ADMIN_EDIT_JOKE,
            target_type="Joke",
            target_id=joke.id,
            details=form.justification.data
        )
        db.session.add(new_action)
        # 3. Commit
        db.session.commit()
        flash('Admin edit successful. Action logged.')
        return redirect(url_for('admin_panel'))
    elif request.method == 'GET':
        form.body.data = joke.body
    return render_template(
        'admin_edit_joke.html',
        title='Admin Edit Joke',
        form=form,
        joke=joke,
    )


@app.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = AdminUserForm()
    if form.validate_on_submit():
        if user.role != form.role.data:
            # 1. Apply the change
            user.role = form.role.data
            # 2. Log action
            new_action = UserAction(
                user=current_user,
                action_type=UserAction.ADMIN_EDIT_USER,
                target_type="User",
                target_id=user.id,
                details=form.justification.data
            )
            db.session.add(new_action)
            # 3. Commit everything
            db.session.commit()
            flash(f"Updated {user.username}'s role to {user.role}.")
        else:
            flash('No changes made.')
        return redirect(url_for('admin_panel'))
    elif request.method == 'GET':
        form.role.data = user.role
    return render_template(
        'admin_edit_user.html',
        title='Admin Edit User',
        form=form,
        user=user,
    )


@app.route('/admin/delete_joke/<int:joke_id>', methods=['POST'])
@login_required
@admin_required
def admin_delete_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    db.session.delete(joke)
    db.session.commit()
    flash("Joke deleted by admin.")
    return redirect(url_for('admin_panel'))


@app.route('/rate_joke/<int:joke_id>', methods=['GET', 'POST'])
@login_required
def rate_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    form = RatingForm()
    # --- RBAC / Business Logic Checks ---
    # 1. You can't rate your own joke
    if joke.author == current_user:
        flash("You cannot rate your own joke.", "error")
        return redirect(url_for('index'))
    # 2. You can only rate a joke once
    existing_rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke.id
    ).first()
    if existing_rating:
        flash("You have already rated this joke.", "info")
        return redirect(url_for('index'))
    # --- End Checks ---
    if form.validate_on_submit():
        new_rating = Rating(
            score=form.score.data,
            user_id=current_user.id,
            joke_id=joke.id
        )
        db.session.add(new_rating)
        db.session.commit()
        flash("Your rating has been submitted!", "success")
        return redirect(url_for('index'))
    return render_template(
        'rate_joke.html',
        title='Rate Joke',
        form=form,
        joke=joke,
    )


@app.route('/api/jokes', methods=['GET'])
def api_jokes():
    jokes = Joke.query.order_by(Joke.timestamp.desc()).all()

    jokes_list = []
    for joke in jokes:
        jokes_list.append({
            'id': joke.id,
            'body': joke.body,
            'timestamp': joke.timestamp.isoformat() if joke.timestamp else None,
            'author_username': joke.author.username,
            'ai_rating': joke.ai_rating
        })

    return jsonify({
        'jokes': jokes_list,
        'count': len(jokes_list)
    })