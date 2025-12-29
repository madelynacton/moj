from moj.models import User, Joke, UserAction
from moj import db


def test_hello_world(client):
    """
    GIVEN a configured test client (from conftest.py)
    WHEN the '/' route is requested (GET)
    THEN check that the response is a 302 (redirect)
    """
    # The index route is now protected by @login_required
    # An unauthenticated client should be redirected.
    response = client.get('/')
    assert response.status_code == 302
    assert 'login' in response.location  # Check that it redirects to login


def test_edit_joke(client, app):
    # Create a test user
    with app.app_context():
        user = User(username='testuser', email='pw@example.com')
        user.set_password('123456OldPassword!')
        db.session.add(user)
        db.session.commit()

        joke = Joke(body='Original text', author=user)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log the user in
    client.post('/login', data={
        'username': 'testuser',
        'password': '123456OldPassword!'
    }, follow_redirects=True)

    # Submit edited joke text
    post = client.post(f'/edit_joke/{joke_id}', data={
        'body': 'Edited text'
    }, follow_redirects=True)
    assert post.status_code == 200

    # Check DB that the joke has been updated
    with app.app_context():
        updated = Joke.query.get(joke_id)
        assert updated is not None
        assert updated.body == 'Edited text'


def test_cannot_edit_others_joke(client, app):
    # Create new users
    with app.app_context():
        user1 = User(username='testuser1', email='pw@example.com')
        user1.set_password('123456OldPassword!')
        db.session.add(user1)
        db.session.commit()

        user2 = User(username='testuser2', email='pw2@example.com')
        user2.set_password('123456OldPassword!')
        db.session.add(user2)
        db.session.commit()

        joke = Joke(body='user1 joke', author=user1)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log user2 in
    client.post('/login', data={
        'username': 'testuser2',
        'password': '123456OldPassword!'
    }, follow_redirects=True)

    # Attempt to POST edit to user_a's joke
    post = client.post(f'/edit_joke/{joke_id}', data={
        'body': 'user2 edit'
    }, follow_redirects=False)

    # Should be forbidden
    assert post.status_code == 403

    # Confirm the joke body was not changed in DB
    with app.app_context():
        unchanged = Joke.query.get(joke_id)
        assert unchanged.body == 'user1 joke'


def test_delete_joke(client, app):
    # Create a test user
    with app.app_context():
        user = User(username='testuser', email='pw@example.com')
        user.set_password('123456OldPassword!')
        db.session.add(user)
        db.session.commit()

        joke = Joke(body='Test text', author=user)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log the user in
    client.post('/login', data={
        'username': 'testuser',
        'password': '123456OldPassword!'
    }, follow_redirects=True)

    # Delete the joke
    resp = client.post(f'/delete_joke/{joke_id}', follow_redirects=True)
    assert resp.status_code == 200

    # Confirm it's gone
    with app.app_context():
        deleted = Joke.query.get(joke_id)
        assert deleted is None


def test_cannot_delete_others_joke(client, app):
    # Create new users
    with app.app_context():
        user1 = User(username='testuser1', email='pw@example.com')
        user1.set_password('123456OldPassword!')
        db.session.add(user1)
        db.session.commit()

        user2 = User(username='testuser2', email='pw2@example.com')
        user2.set_password('123456OldPassword!')
        db.session.add(user2)
        db.session.commit()

        joke = Joke(body='user1 joke', author=user1)
        db.session.add(joke)
        db.session.commit()
        joke_id = joke.id

    # Log user2 in
    client.post('/login', data={
        'username': 'testuser2',
        'password': '123456OldPassword!'
    }, follow_redirects=True)

    # Attempt to delete to user1's joke
    post = client.post(f'/delete_joke/{joke_id}', follow_redirects=False)

    # Should be forbidden
    assert post.status_code == 403

    # Confirm the joke body was not changed in DB
    with app.app_context():
        unchanged = Joke.query.get(joke_id)
        assert unchanged is not None
        assert unchanged.body == 'user1 joke'


def test_my_activity_page(client, app):
    """GIVEN a logged-in user with two actions and another user with one action
    WHEN the logged-in user GETS /my_activity
    THEN the response is 200 OKm and contains only the logged-in user's actions
    """

    with app.app_context():
        user1 = User(username='user1', email='user1@example.com')
        user1.set_password('password123')
        user2 = User(username='user2', email='user2@example.com')
        user2.set_password('password456')

        db.session.add_all([user1, user2])
        db.session.commit()

        action1_user1 = UserAction(user=user1,
                                   action_type=UserAction.CREATE_JOKE,
                                   target_type='Joke',
                                   target_id=1,
                                   details='User1 created a joke.'
                                   )
        action2_user1 = UserAction(user=user1,
                                   action_type=UserAction.LOGIN,
                                   details='User1 logged in.'
                                   )

        action1_user2 = UserAction(user=user2,
                                   action_type=UserAction.CREATE_JOKE,
                                   target_type='Joke',
                                   target_id=2,
                                   details='User2 created a joke.'
                                   )

        db.session.add_all([action1_user1, action2_user1, action1_user2])
        db.session.commit()

        client.post('/login', data={'username': 'user1', 'password': 'password123'},
                    follow_redirects=True)

    response = client.get('/my_activity')
    assert response.status_code == 200

    assert b'User1 created a joke.' in response.data
    assert b'User1 logged in.' in response.data

    assert b'Create Joke' in response.data
    assert b'User Login' in response.data

    assert b'User2 created a joke.' not in response.data
