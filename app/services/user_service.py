from http.client import HTTPException


class UserService:
    def __init__(self,db: Session, repo: UserRepository):
        self.db = db
        self.repo = repo
    def register(self, data: UserCreate):
        if self.repo.check_user(data):
            raise HTTPException(409,"Username already exists")
        user = User(email=data.email,username=data.username,password=
            hash_password(data.password),name=data.name)
        self.repo.add(user)
        self.db.commit()
        return user