from os import getenv
from ingestion.http import get


class tmdbClient:
    """
    Client for interacting with the TMDB API.
    """
    BASE_URL = "https://api.themoviedb.org/3"

    def __init__(self):
        self.token = getenv("TMDB_API_KEY")

        if not self.token:
            raise ValueError("TMDB_API_KEY environment variable is not set.")

        self.headers = {
            "Authorization": f"Bearer {self.token}"
            ,"accept": "application/json"
        }

    def get_popular(self, page: int | None = None) -> dict:
        """
        Fetch details for a specific movie from TMDB.
        """

        url = f"{self.BASE_URL}/person/popular"

        params = {
            "page": page
        }

        #if params:
        #    request_params.update(params)

        return get(url, params=params, headers=self.headers)
