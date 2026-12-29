from config.credentials import admin


def get_admin_payload():
    return {
        "email": admin['email'],
        "password": admin['password']
    }
