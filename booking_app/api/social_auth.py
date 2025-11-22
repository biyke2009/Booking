from fastapi import APIRouter, Request
from booking_app.config import settings
from authlib.integrations.starlette_client import OAuth


social_router=APIRouter(prefix='/oauth', tags=['Social Auth'])

oauth=OAuth()
oauth.register(
    name='github',
    client_id=settings.GITHUB_CLIENT_ID,
    secret_key=settings.GITHUB_KEY,
    authhorize_url='https://github.com/login/oauth/authorize'
)

oauth.register(
    name='google ',
    client_id=settings,
    secret_key=settings,
    authorize_url="https://accounts.google.com/o/oauth2/auth",
    client_kwargs={"scope": "openid profile email"},
)


@social_router.get('/github')
async def login_github(request:Request):
    redirect_url=request.url_for(settings.GITHUB_URL)
    return await oauth.github.authorize_redirect(request, redirect_url)



@social_router.get('/google')
async def login_github(request:Request):
    redirect_url=settings
    return await oauth.google.authorize_redirect(request, redirect_url)