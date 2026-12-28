class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    def check_user(self, data: UserCreate):
        return self.db.scalar(select(User).where(User.email == data.email))
    def add(self, user:User):
        self.db.add(user)