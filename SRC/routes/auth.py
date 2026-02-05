
from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")

@router.get("/")
def show_signup_page(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )

@router.post("/login")
def signup_user(request: Request ,email=Form(...), password=Form (...)):
    response=db.auth.sign_up({"email":email,  # type: ignore
                              "password":password})
    print(response.user.id)
    print(response.session.access_token)
    
    return "user created sucessfully"

    