"""Serve the factor research dashboard on this computer."""

import argparse
import webbrowser
from pathlib import Path
from threading import Timer

from agent1.core import read_json
from agent6.pipeline import PipelineOptions
from dashboard.server import DashboardServer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true", help="Open the local dashboard in the default browser")
    parser.add_argument("--config", type=Path, help="JSON overrides for the dashboard's default run settings")
    args = parser.parse_args()
    defaults = PipelineOptions.from_dict(read_json(args.config)) if args.config else PipelineOptions()
    with DashboardServer(args.port, defaults=defaults) as server:
        url = f"http://127.0.0.1:{server.server_address[1]}"
        print(f"Local dashboard: {url}", flush=True)
        if args.open:
            Timer(0.2, webbrowser.open, args=(url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
