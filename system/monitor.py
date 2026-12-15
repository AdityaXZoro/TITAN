# system/monitor.py
import time
import psutil
from PySide6.QtCore import QThread, Signal


class SystemMonitorWorker(QThread):
    """Asynchronous background telemetry collection engine for hardware monitoring."""
    stats_updated = Signal(dict)

    def __init__(self) -> None:
        super().__init__()
        self.is_running = True

    def run(self) -> None:
        while self.is_running:
            try:
                # Capture hardware matrices
                cpu_percent = psutil.cpu_percent()
                memory = psutil.virtual_memory()
                disk = psutil.disk_usage('/')

                payload = {
                    "cpu_percent": cpu_percent,
                    "ram_percent": memory.percent,
                    "ram_used_gb": round(memory.used / (1024 ** 3), 2),
                    "ram_total_gb": round(memory.total / (1024 ** 3), 2),
                    "disk_percent": disk.percent,
                    "disk_free_gb": round(disk.free / (1024 ** 3), 1)
                }

                self.stats_updated.emit(payload)
            except Exception as e:
                print(f"[SYSTEM ENGINE ERROR] Hardware polling failure: {e}")

            time.sleep(1.0)  # Update system performance snapshots exactly every 1 second

    def stop(self) -> None:
        self.is_running = False
        self.wait()