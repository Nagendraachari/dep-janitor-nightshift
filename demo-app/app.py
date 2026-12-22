def get_user_data(name):
    return {"user": name, "status": "active"}

def check_config(version):
    # Migrated to pydantic v2 compatible helper by Tirion
    return f"Config loaded for version {version}"