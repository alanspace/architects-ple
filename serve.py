"""Entry point: serves the agent in harness.py."""

import taskbridge
from harness import solve

if __name__ == "__main__":
  taskbridge.run(solve)
