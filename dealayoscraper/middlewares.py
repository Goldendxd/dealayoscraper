import logging
import random
from pathlib import Path

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent

HEADERS_FILE = BASE_DIR / "headers.txt"
PROXIES_FILE = BASE_DIR / "proxies.txt"


def load_lines(path):
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def load_proxies(path):
    proxies = []
    for line in load_lines(path):
        if line.startswith(("socks4://", "socks5://")):
            continue
        if not line.startswith(("http://", "https://")):
            line = "http://" + line
        proxies.append(line)
    return proxies


USER_AGENTS = load_lines(HEADERS_FILE)
PROXIES = load_proxies(PROXIES_FILE)
print(f"Loaded {len(USER_AGENTS)} user agents, {len(PROXIES)} proxies")


class RandomUserAgentMiddleware:
    def process_request(self, request):
        if USER_AGENTS:
            request.headers["User-Agent"] = random.choice(USER_AGENTS)
        logger.info(f"UA: {request.headers.get('User-Agent')}")
        return None


class RandomProxyMiddleware:
    def process_request(self, request):
        if PROXIES:
            request.meta["proxy"] = random.choice(PROXIES)
        logger.info(f"PROXY: {request.meta.get('proxy')}")
        return None