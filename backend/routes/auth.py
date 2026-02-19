from flask import Blueprint, redirect, request, session, url_for
from urllib.parse import urlencode
import requests
from config import Config

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login')
def login():
    # Redirect to Auth0's login page
    params = {
        'client_id': Config.AUTH0_CLIENT_ID,
        'response_type': 'code',
        'scope': 'openid profile email',
        'redirect_uri': Config.AUTH0_CALLBACK_URL,
        'audience': Config.AUTH0_AUDIENCE,
    }
    url = f"https://{Config.AUTH0_DOMAIN}/authorize?{urlencode(params)}"
    return redirect(url)


@auth_bp.route('/callback')
def callback():
    # Exchange code for token
    code = request.args.get('code')
    token_url = f"https://{Config.AUTH0_DOMAIN}/oauth/token"
    data = {
        'grant_type': 'authorization_code',
        'client_id': Config.AUTH0_CLIENT_ID,
        'client_secret': Config.AUTH0_CLIENT_SECRET,
        'code': code,
        'redirect_uri': Config.AUTH0_CALLBACK_URL,
    }
    resp = requests.post(token_url, json=data)
    resp.raise_for_status()
    tokens = resp.json()

    # retrieve user info
    userinfo_url = f"https://{Config.AUTH0_DOMAIN}/userinfo"
    headers = {'authorization': f"Bearer {tokens['access_token']}"}
    userinfo_resp = requests.get(userinfo_url, headers=headers)
    userinfo_resp.raise_for_status()
    userinfo = userinfo_resp.json()

    session['user'] = userinfo

    return redirect(url_for('index'))


@auth_bp.route('/logout')
def logout():
    session.clear()
    params = {
        'returnTo': url_for('index', _external=True),
        'client_id': Config.AUTH0_CLIENT_ID
    }
    logout_url = f"https://{Config.AUTH0_DOMAIN}/v2/logout?{urlencode(params)}"
    return redirect(logout_url)
