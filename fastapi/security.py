class HTTPAuthorizationCredentials:
    def __init__(self, scheme, credentials):
        self.scheme = scheme
        self.credentials = credentials

class HTTPBearer:
    def __init__(self, auto_error=True):
        self.auto_error = auto_error
    def __call__(self, request):
        # In tests we don't need actual authentication logic
        return None
