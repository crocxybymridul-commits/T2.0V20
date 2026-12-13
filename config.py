import os
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN=os.getenv("LANDING_BOT_TOKEN","").strip()
ADMIN_ID=int(os.getenv("LANDING_ADMIN_ID","0") or 0)
# Persistent state must live outside the deploy/release directory whenever a
# mounted volume exists. Migrate legacy local files independently (an empty
# /data/instances directory must not prevent copying the old instances).
_DEFAULT_DATA_ROOT="/data" if os.path.isdir("/data") else "."
DB_PATH=os.getenv("LANDING_DB_PATH",os.path.join(_DEFAULT_DATA_ROOT,"landing_bot.db"))
INSTANCE_ROOT=os.getenv("INSTANCE_ROOT",os.path.join(_DEFAULT_DATA_ROOT,"instances"))
if _DEFAULT_DATA_ROOT=="/data":
    import shutil
    from pathlib import Path
    _legacy_db=Path("landing_bot.db")
    _target_db=Path(DB_PATH)
    _legacy_instances=Path("instances")
    _target_instances=Path(INSTANCE_ROOT)
    _target_db.parent.mkdir(parents=True,exist_ok=True)
    _target_instances.parent.mkdir(parents=True,exist_ok=True)
    if not _target_db.exists() and _legacy_db.is_file():
        shutil.copy2(_legacy_db,_target_db)
    if _legacy_instances.is_dir():
        for _child in _legacy_instances.iterdir():
            _dest=_target_instances/_child.name
            if not _dest.exists():
                if _child.is_dir(): shutil.copytree(_child,_dest)
                elif _child.is_file(): shutil.copy2(_child,_dest)
TEMPLATE_ROOT=os.getenv("TEMPLATE_ROOT","px9v_template")
MASTER_INSTANCE_KEY=os.getenv("MASTER_INSTANCE_KEY","CHANGE_THIS_TO_A_LONG_RANDOM_SECRET")
# Create persistent directories before SQLite/provisioning starts.
from pathlib import Path as _Path
_Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)
_Path(INSTANCE_ROOT).mkdir(parents=True, exist_ok=True)
REVOKE_DELETE_FILES=os.getenv("REVOKE_DELETE_FILES","true").lower() in ("1","true","yes")

# Optional additional landing/father administrators (comma-separated Telegram IDs).
try:
    ADMIN_IDS = list(dict.fromkeys([ADMIN_ID] + [int(x.strip()) for x in os.getenv("LANDING_ADMIN_IDS", "").split(",") if x.strip()]))
except ValueError:
    ADMIN_IDS = [ADMIN_ID]
