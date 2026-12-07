import sys
from pathlib import Path

# Щоб імпорти web.* і functions/commands працювали з будь-якої папки запуску
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from web.view import render_app


def main():
    render_app()


if __name__ == "__main__":
    main()
