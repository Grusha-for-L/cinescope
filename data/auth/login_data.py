from config.credentials import regular_user, admin


def get_login_payload():
    return {
        "email": regular_user['email'],
        "password": regular_user['password']
    }


def get_admin_payload():
    return {
        "email": admin['email'],
        "password": admin['password']
    }
