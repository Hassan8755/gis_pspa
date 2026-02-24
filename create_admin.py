from werkzeug.security import generate_password_hash

hashed = generate_password_hash("gis@pspa")

print("Your admin password hash is:")
print(hashed)