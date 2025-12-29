from moj import db
from moj.models import User, UserAction


def make_users():
    user = User(username='testuser', email='user@a.com', role='user')
    user.set_password('a')
    admin = User(username='admin', email='admin@a.com', role='admin')
    admin.set_password('a')
    return user, admin


def test_admin_can_edit_user_role(client, app):
    """GIVEN an admin and a normal user,
       WHEN admin POSTs new role,
       THEN user role is updated."""
    with app.app_context():
        user, admin = make_users()
        db.session.add_all([user, admin])
        db.session.commit()
        user_id = user.id
        admin_id = admin.id

    client.post('/login', data={'username': 'admin', 'password': 'a'})
    response = client.post(f'/admin/edit_user/{user_id}', data={
        'role': 'admin',
        'justification': 'Promotion test'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b'Admin Panel' in response.data

    with app.app_context():
        updated_user = db.session.get(User, user_id)
        assert updated_user.role == 'admin'

        action = UserAction.query.filter_by(
            action_type=UserAction.ADMIN_EDIT_USER,
            target_id=user_id).first()

        assert action is not None, "UserAction should have been created"
        assert action.user_id == admin_id, "Action should be attributed to admin"
        assert action.target_type == 'User', "Target type should be 'User'"
        assert action.details == 'Promotion test', "Details should have justification"


def test_user_cannot_edit_user_role(client, app):
    """GIVEN two normal users,
       WHEN one tries to edit another,
       THEN abort(403) and role unchanged."""
    with app.app_context():
        user1, admin = make_users()
        user2 = User(username='user2', email='user2@a.com', role='user')
        user2.set_password('a')
        db.session.add_all([user1, user2])
        db.session.commit()
        user1_id = user1.id

    client.post('/login', data={'username': 'user2', 'password': 'a'})
    response = client.post(f'/admin/edit_user/{user1_id}', data={
        'role': 'admin',
        'justification': 'Unauthorized change'
    })
    assert response.status_code == 403

    with app.app_context():
        unchanged_user = db.session.get(User, user1_id)
        assert unchanged_user.role == 'user'
