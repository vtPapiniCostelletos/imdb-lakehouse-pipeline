import boto3
import os


class S3Client:
    """
    Client for interacting with the S3 API.
    """

    __slots__ = ("__client") #For security and memory optimization, this class uses __slots__ to restrict the attributes that can be set on instances of S3Client. In this case, only the __client attribute is allowed.

    def __init__(self):

        self.__client = boto3.client(
            "s3"
            ,endpoint_url=os.getenv("RUSTFS_ENDPOINT")
            ,aws_access_key_id=os.getenv("RUSTFS_ACCESS_KEY")
            ,aws_secret_access_key=(os.getenv("RUSTFS_SECRET_KEY")).strip()
            ,region_name="us-east-1"
        )

    def s3list_buckets(self) -> list[str]:
        """
        List all buckets in the S3 account.
        """
        return self.__client.list_buckets()

    def s3upload_file(self, file_name: str, bucket: str, object_name: str = None):
        """
        Upload a file to an S3 bucket.
        """
        if object_name is None:
            object_name = os.path.basename(file_name)

        self.__client.upload_file(file_name, bucket, object_name)

    def s3download_file(self, bucket: str, object_name: str, file_name: str):
        """
        Download a file from an S3 bucket.
        """
        self.__client.download_file(bucket, object_name, file_name)
