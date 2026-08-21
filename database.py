class _Auth:
    def get_user(self, token):
        # Stub: raise exception to simulate invalid token
        raise Exception("Invalid token")

class _Client:
    def __init__(self):
        self.auth = _Auth()

def get_supabase_client():
    return _Client()
