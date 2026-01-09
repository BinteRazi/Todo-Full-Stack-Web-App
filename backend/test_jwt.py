try:
    import jwt
    print("JWT module found")
except ImportError as e:
    print(f"JWT module not found: {e}")