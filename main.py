class Session:
    def __init__(self, session_id, user_id, expires_at):
        self.session_id = session_id
        self.user_id = user_id
        self.expires_at = expires_at

class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, user_id, expires_at):
        session_id = str(len(self.sessions) + 1)
        session = Session(session_id, user_id, expires_at)
        self.sessions[session_id] = session
        return session_id

    def get_session(self, session_id):
        return self.sessions.get(session_id)

    def delete_session(self, session_id):
        if session_id in self.sessions:
            del self.sessions[session_id]

    def is_session_active(self, session_id):
        session = self.sessions.get(session_id)
        if session:
            return session.expires_at > datetime.now()
        return False

import datetime

def main():
    session_manager = SessionManager()
    user_id = 1
    expires_at = datetime.datetime.now() + datetime.timedelta(hours=1)
    session_id = session_manager.create_session(user_id, expires_at)
    print(session_id)
    session = session_manager.get_session(session_id)
    print(session.user_id)
    print(session.expires_at)
    session_manager.delete_session(session_id)
    print(session_manager.is_session_active(session_id))

class AuthException(Exception):
    pass

class AuthManager:
    def __init__(self):
        self.users = {}

    def register(self, username, password):
        self.users[username] = password

    def login(self, username, password):
        if username in self.users and self.users[username] == password:
            return True
        return False

    def get_user_id(self, username):
        if username in self.users:
            return username
        return None

auth_manager = AuthManager()
auth_manager.register("admin", "password123")

def authenticate(username, password):
    if auth_manager.login(username, password):
        return auth_manager.get_user_id(username)
    raise AuthException("Invalid credentials")

def get_authenticated_user(session_id, session_manager):
    session = session_manager.get_session(session_id)
    if session:
        return session.user_id
    return None

def validate_session(session_id, session_manager):
    if session_manager.is_session_active(session_id):
        return get_authenticated_user(session_id, session_manager)
    raise AuthException("Session is not active")

session_manager = SessionManager()
expires_at = datetime.datetime.now() + datetime.timedelta(hours=1)
session_id = session_manager.create_session(authenticate("admin", "password123"), expires_at)

try:
    authenticated_user = validate_session(session_id, session_manager)
    print(authenticated_user)
except AuthException as e:
    print(e)
finally:
    session_manager.delete_session(session_id)