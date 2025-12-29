from moj.models import User
from moj import db


def test_register_new_user(client):
    """
    GIVEN a client and a new user's details
    WHEN the '/register' route is posted to (POST)
    THEN check that the user is created in the database and they are
            redirected to the login page.
    """
    # 1. Post the form data to the register route
    response = client.post('/register', data={
        'username': 'newuser',
        'email': 'new@example.com',
        'password': 'password123',
        'password2': 'password123'
    }, follow_redirects=True)  # <-- 'follow_redirects' is key!

    # 2. Check the response
    assert response.status_code == 200
    # Check that we were redirected to the login page
    assert b'Sign In' in response.data
    assert b'Congratulations' in response.data  # Check for flash message

    # 3. Check the database
    user = User.query.filter_by(username='newuser').first()
    assert user is not None
    assert user.email == 'new@example.com'
    assert user.check_password('password123')
    assert not user.check_password('wrongpassword')


def test_login_and_logout_user(client, app):
    """
    GCIVEN a client and a test user
    WHEN the '/login' and '/logout' routes are used
    THEN check that the user session is managed correctly.
    """
    # --- Create a test user in the database ---
    # We need a user to log in *with*
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('testpassword')
        db.session.add(user)
        db.session.commit()

    # --- Test Login ---
    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'testpassword'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Home' in response.data  # Redirected to index
    assert b'Sign In' not in response.data  # Login link is gone
    assert b'Logout' in response.data  # Logout link appears

    # --- Test Logout ---
    response = client.get('/logout', follow_redirects=True)

    assert response.status_code == 200
    assert b'Sign In' in response.data  # Redirected to login
    assert b'Logout' not in response.data  # Logout link is gone


def test_change_password(client, app):
    """
    GIVEN an authenticated user
    WHEN they submit the change_password form with a correct old password
    THEN their password should be updated in the database
    """
    # 1. Create a test user
    with app.app_context():
        user = User(username='passworduser', email='pw@example.com')
        user.set_password('123456OldPassword!')
        db.session.add(user)
        db.session.commit()

    # 2. Log the user in
    client.post('/login', data={
        'username': 'passworduser',
        'password': '123456OldPassword!'
    }, follow_redirects=True)

    # 3. Submit the change password form
    response = client.post('/change_password', data={
        'old_password': '123456OldPassword!',
        'new_password': '123456NewPassword!',
        'new_password2': '123456NewPassword!'
    }, follow_redirects=True)

    # 4. Check for success message
    assert response.status_code == 200
    assert b'Successfully changed password!' in response.data

    # 5. Confirm password was changed in the database
    with app.app_context():
        user = User.query.filter_by(username='passworduser').first()
        assert user is not None
        assert user.check_password('123456NewPassword!')  # new password works!
        assert not user.check_password('123456OldPassword!')  # old password no longer valid

    # 6. Log out and log back in with new password to confirm
    client.get('/logout', follow_redirects=True)
    login_with_new_password = client.post('/login', data={
        'username': 'passworduser',
        'password': '123456NewPassword!'
    }, follow_redirects=True)

    assert b'Logout' in login_with_new_password.data  # Login success!
