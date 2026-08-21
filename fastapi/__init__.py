class HTTPException(Exception):
    def __init__(self, status_code, detail=None, headers=None):
        self.status_code = status_code
        self.detail = detail
        self.headers = headers

class Depends:
    def __init__(self, func=None):
        self.func = func

class status:
    HTTP_401_UNAUTHORIZED = 401

# Expose submodule names for imports
from . import security
