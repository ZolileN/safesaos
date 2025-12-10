import os
from functools import lru_cache
from typing import List

from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
import httpx


class AuthSettings(BaseModel):
    auth0_domain: str
    auth0_audience: str
    auth0_algorithms: List[str]


@lru_cache
def get_auth_settings() -> AuthSettings:
    domain = os.getenv("AUTH0_DOMAIN", "")
    audience = os.getenv("AUTH0_API_AUDIENCE", "")
    algorithms = os.getenv("AUTH0_ALGORITHMS", "RS256").split(",")
    if not domain or not audience:
        raise RuntimeError("AUTH0_DOMAIN and AUTH0_API_AUDIENCE must be set")
    return AuthSettings(auth0_domain=domain, auth0_audience=audience, auth0_algorithms=algorithms)


reusable_oauth2 = HTTPBearer(auto_error=True)


async def get_jwks(auth_settings: AuthSettings) -> dict:
    jwks_url = f"https://{auth_settings.auth0_domain}/.well-known/jwks.json"
    async with httpx.AsyncClient() as client:
        resp = await client.get(jwks_url)
        resp.raise_for_status()
        return resp.json()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(reusable_oauth2),
    auth_settings: AuthSettings = Depends(get_auth_settings),
):
    token = credentials.credentials
    jwks = await get_jwks(auth_settings)
    unverified_header = jwt.get_unverified_header(token)
    kid = unverified_header.get("kid")
    public_key = None

    for key in jwks.get("keys", []):
        if key.get("kid") == kid:
            public_key = jwt.algorithms.RSAAlgorithm.from_jwk(key)  # type: ignore[attr-defined]
            break

    if public_key is None:
        raise HTTPException(status_code=401, detail="Invalid token header")

    try:
        payload = jwt.decode(
            token,
            public_key,
            audience=auth_settings.auth0_audience,
            issuer=f"https://{auth_settings.auth0_domain}/",
            algorithms=auth_settings.auth0_algorithms,
        )
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload
