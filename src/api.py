from dotenv import load_dotenv
from kaggle.api.kaggle_api_extended import KaggleApi
from rich import print

load_dotenv()


def get_api_object() -> KaggleApi:
    api = KaggleApi()
    api.authenticate()
    return api


def download_file(
    api_object: KaggleApi, file_name: str, output_path: str, unzip_data: bool
) -> bool:
    try:
        api_object.dataset_download_files(file_name, path=output_path, unzip=unzip_data)
        return True
    except Exception as e:
        print(f"Could not get data. Full Traceback:\n{e.__traceback__}")
        return False


def main() -> None:
    file_name = "lovishbansal123/sales-of-a-supermarket"
    output_file_path = "data/"
    unzip = True
    kaggle_api = get_api_object()
    got_data = download_file(kaggle_api, file_name, output_file_path, unzip)
    if got_data:
        print(f"[green]We retrieved the data {file_name} from Kaggle")
    else:
        print(f"[red]Unable to retrieve data {file_name} from Kaggle")


if __name__ == "__main__":
    main()
