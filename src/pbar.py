import requests
import time
from tqdm import tqdm
from src.config import get_config
from src.plotter import Plotter
from src.db_logger import DBLogger

class DiscordProgressBar:
    def __init__(self, iterable, desc="Training", total=None):
        self.iterable = iterable
        self.desc = desc
        self.total = total if total is not None else len(iterable)
        self.n = 0
        self.start_t = time.time()
        self.last_update_t = 0
        self.last_plot_n = 0
        self.message_id = None
        
        self.history = []
        self.postfix = {}
        
        self.config = get_config()
        self.base_url = f"https://discord.com/api/v10/channels/{self.config.channel_id}/messages"
        self.headers = {
            "Authorization": f"Bot {self.config.discord_token}"
        }

        self.plotter = Plotter(self.config.plotting)
        self.db_logger = DBLogger(self.config.database)

    def _get_headers(self, json=True):
        h = self.headers.copy()
        if json:
            h["Content-Type"] = "application/json"
        return h

    def _send_message(self, content):
        payload = {"content": content}
        try:
            response = requests.post(self.base_url, headers=self._get_headers(), json=payload)
            response.raise_for_status()
            self.message_id = response.json()["id"]
        except Exception as e:
            print(f"Error sending Discord message: {e}")

    def _edit_message(self, content):
        if not self.message_id: return
        url = f"{self.base_url}/{self.message_id}"
        payload = {"content": content}
        try:
            requests.patch(url, headers=self._get_headers(), json=payload).raise_for_status()
        except Exception as e:
            print(f"Error editing Discord message: {e}")

    def _upload_chart(self, image_buf):
        """Upload image to Discord as a new message."""
        files = {"file": ("chart.png", image_buf, "image/png")}
        payload = {"content": f"**{self.desc}**: Progress Snapshot (Step {self.n})"}
        try:
            requests.post(self.base_url, headers=self._get_headers(json=False), data=payload, files=files).raise_for_status()
        except Exception as e:
            print(f"Error uploading chart: {e}")

    def _get_postfix_str(self):
        if not self.postfix: return ""
        items = [f"{k}: {v:.4f}" if isinstance(v, (float, int)) else f"{k}: {v}" for k, v in self.postfix.items()]
        return " [" + ", ".join(items) + "]"

    def _format_bar(self):
        elapsed = time.time() - self.start_t
        bar = tqdm.format_meter(self.n, self.total, elapsed)
        return f"**{self.desc}**{self._get_postfix_str()}\n```\n{bar}\n```"

    def log(self, metrics: dict):
        entry = {"step": self.n, "timestamp": time.time(), **metrics}
        self.history.append(entry)
        self.postfix.update(metrics)
        if self.config.database.enabled:
            self.db_logger.log_step(self.n, metrics)

    def _should_plot(self):
        if not self.config.plotting.enabled: return False
        return (self.n - self.last_plot_n) >= self.config.plotting.interval

    def update(self, n=1):
        self.n += n
        current_t = time.time()
        
        # 1. Update text bar
        if (current_t - self.last_update_t >= self.config.update_interval) or (self.n >= self.total):
            self._edit_message(self._format_bar())
            self.last_update_t = current_t

        # 2. Update plotting
        if self._should_plot():
            buf = self.plotter.generate_chart(self.history)
            if buf:
                self._upload_chart(buf)
            self.last_plot_n = self.n

    def __iter__(self):
        self._send_message(f"**{self.desc}**: Starting...")
        for item in self.iterable:
            yield item
            self.update(1)
        self._edit_message(f"**{self.desc}**: Training Complete! ✅")
