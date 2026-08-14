from modules.auth.auth_service import register_user, login_user
import time

u = f"testuser_{int(time.time())}"
p = "s3cret"

print('Registering', u)
print('Register result ->', register_user(u,p))
print('Login result ->', bool(login_user(u,p)), login_user(u,p))
