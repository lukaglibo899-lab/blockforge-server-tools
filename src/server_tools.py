"""Display local example server settings. No network operations."""
import json
from pathlib import Path


def main():
    path = Path(__file__).resolve().parents[1] / 'config' / 'settings.json'
    config = json.loads(path.read_text(encoding='utf-8'))
    print(f"{config['project']} | players: {config['max_players']}")


if __name__ == '__main__':
    main()
