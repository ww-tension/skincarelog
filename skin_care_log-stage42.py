# === Stage 42: Ротация резервных копий ===
# Project: SkinCareLog
import os
import glob
import time
import shutil
import logging
from datetime import datetime

logger = logging.getLogger("scl.backups")

class DataBackupRotator:
    """Creates timestamped backups of a data file and keeps only the last N."""

    def __init__(self, data_file, max_backups=5, backup_dir="backups"):
        self.data_file = data_file
        self.max_backups = max_backups
        self.backup_dir = backup_dir

    def _safe_path(self, filename):
        return os.path.join(self.backup_dir, "backup_" + filename)

    def _list_existing(self):
        files = glob.glob(self._safe_path("*"))
        files = [f for f in files if os.path.isfile(f)]
        return sorted(files)

    def _rotate(self):
        backups = self._list_existing()
        if len(backups) > self.max_backups:
            for old in backups[:-self.max_backups]:
                try:
                    os.remove(old)
                    logger.info("Removed stale backup: %s", os.path.basename(old))
                except OSError:
                    logger.warning("Could not remove %s", old)

    def backup(self):
        if not os.path.exists(self.data_file):
            logger.warning("Source data file does not exist: %s", self.data_file)
            return False

        os.makedirs(self.backup_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        target = self._safe_path(timestamp)

        shutil.copy2(self.data_file, target)
        self._rotate()
        logger.info("Saved backup to %s", target)
        return True

    def list_backups(self):
        backups = self._list_existing()
        backups.sort(reverse=True)
        return [
            {
                "path": b,
                "size": os.path.getsize(b),
                "modified": datetime.fromtimestamp(os.path.getmtime(b)).isoformat(),
            }
            for b in backups
        ]

    def prune(self):
        self._rotate()
        logger.info("Pruned backups. Remaining: %d", len(self._list_existing()))
