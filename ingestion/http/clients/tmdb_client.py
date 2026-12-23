from os import getenv
from ingestion.http.http_utils import get


class TmdbClient:
    """
    Client for interacting with the TMDB API.
    """

    BASE_URL = "https://api.themoviedb.org/3"
    __slots__ = ("__token") #For security and memory optimization, this class uses __slots__ to restrict the attributes that can be set on instances of TmdbClient. In this case, only the __token attribute is allowed.
     

    def __init__(self):
        token = (getenv("TMDB_API_KEY")).strip()

        if not token:
            raise ValueError("TMDB_API_KEY environment variable is not set.")

        self.__token = token

    def __repr__(self) -> str: #For logging and debugging purposes, this method returns a string representation of the TmdbClient instance.
        return "TmdbClient()"

    def __headers(self) -> {dict:dict}: #For internal use only, this method returns the headers required for making requests to the TMDB API, including the authorization token.
        
        return {
            "Authorization": f"Bearer {self.__token}"
        }     

    def get_popular_person(self, page: int | None = None) -> dict:
        """
        Fetch details for a specific person from TMDB.
        """

        url = f"{self.BASE_URL}/person/popular"

        params = {
            "page": page
        }

        return get(url, params=params, headers=self.__headers())

    def get_popular_movie(self, page: int | None = None) -> dict:
        """
        Fetch details for a specific movie from TMDB.
        """

        url = f"{self.BASE_URL}/movie/top_rated"

        params = {
            "page": page
        }

        return get(url, params=params, headers=self.__headers())

    def get_details(self, entity_type: ["person", "movie"], entity_id: int) -> dict:
        """
        Fetch details for a specific person or movie from TMDB.
        """

        url = f"{self.BASE_URL}/{entity_type}/{entity_id}"

        return get(url, headers=self.__headers())
