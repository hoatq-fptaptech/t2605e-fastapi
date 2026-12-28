# Nối các tầng bằng Depends
from app.controllers.user_controller import UserController
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService


def get_user_controller(db:Session =  Depends(get_db)):
    return UserController(UserService(db,UserRepository(db)))