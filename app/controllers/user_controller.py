from http.client import HTTPException


class UserController:
    def __init__(self, service: UserService):
        self.service = service
    def create(self, data: UserCreate):
        try:
            return self.service.create(data)
        except Exception as e:
            raise HTTPException(409,"Error....")