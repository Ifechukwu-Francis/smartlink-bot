DRY_RUN = True  # change to False once you have the MikroTik

def create_hotspot_user(username, password, hours):
    if DRY_RUN:
        print(f"[DRY RUN] Would create hotspot user {username} / {password} for {hours} hours")
        return True
    raise NotImplementedError("Real MikroTik connection comes later")

if __name__ == "__main__":
    create_hotspot_user("SLTEST1", "ABCD2345", 24)