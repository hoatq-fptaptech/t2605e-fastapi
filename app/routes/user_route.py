router = APIRoute(prefix="/user", tags=["user"])

@router.post("",response_model= UserOut,status_code=201)
def create_user(data: UserCreate,controller: UserController = Depends(get_user_controller)):
    return controller.create_user(data)