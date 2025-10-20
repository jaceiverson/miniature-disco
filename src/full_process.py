from rich import print

from api import main as api_pull
from clean_data import main as clean_data
from tables import save_both as save_data


def main() -> None:
    print("[blue]1. Pulling Data From API")
    # pull data from API
    api_pull()
    # clean it up a little
    print("[blue]2. Cleaning data")
    df = clean_data()
    # save data to sqlite3
    print("[blue]3. Saving to sqlite3")
    save_data(df)


if __name__ == "__main__":
    main()
