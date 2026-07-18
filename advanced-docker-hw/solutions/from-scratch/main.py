import os
import logging
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
    UpdateStatus,
    ScoredPoint,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")
TEST_COLLECTION = "test_collection"


def get_client() -> QdrantClient:
    logger.info("Connect to qdrant")
    client = QdrantClient(QDRANT_URL)
    logger.info("Connection sucess")
    return client


def create_collections(client: QdrantClient) -> None:
    logger.info("Create test collection")
    if client.collection_exists(TEST_COLLECTION):
        logger.info("Collection allready exists. Recreate it")
        client.delete_collection(TEST_COLLECTION)
        logger.info("Collection removed")
    client.create_collection(
        collection_name="test_collection",
        vectors_config=VectorParams(size=4, distance=Distance.DOT),
    )
    logger.info("Collection created")


def insert_random_data(client: QdrantClient) -> None:
    logger.info("Insert fake data")
    operation_info = client.upsert(
        collection_name=TEST_COLLECTION,
        wait=True,
        points=[
            PointStruct(
                id=1,
                vector=[0.05, 0.61, 0.76, 0.74],
                payload={"city": "Berlin"},
            ),
            PointStruct(
                id=2,
                vector=[0.19, 0.81, 0.75, 0.11],
                payload={"city": "London"},
            ),
            PointStruct(
                id=3,
                vector=[0.36, 0.55, 0.47, 0.94],
                payload={"city": "Moscow"},
            ),
            PointStruct(
                id=4,
                vector=[0.18, 0.01, 0.85, 0.80],
                payload={"city": "New York"},
            ),
            PointStruct(
                id=5,
                vector=[0.24, 0.18, 0.22, 0.44],
                payload={"city": "Beijing"},
            ),
            PointStruct(
                id=6,
                vector=[0.35, 0.08, 0.11, 0.44],
                payload={"city": "Mumbai"},
            ),
        ],
    )
    assert operation_info.status == UpdateStatus.COMPLETED, "Failed to create data"


def find_nearest(
    client: QdrantClient,
    query: list[float],
    limit=1,
) -> list[ScoredPoint]:
    logger.info("Find nearest vector")
    search_result = client.query_points(
        collection_name=TEST_COLLECTION,
        query=query,
        with_payload=True,
        limit=limit,
    ).points
    return search_result


if __name__ == "__main__":
    client = get_client()
    create_collections(client)
    insert_random_data(client)
    result = find_nearest(client=client, query=[0.2, 0.1, 0.9, 0.7])
    assert len(result) == 1
    assert result[0] == ScoredPoint(
        id=4,
        version=0,
        score=1.362,
        payload={"city": "New York"},
    )
    logger.info("All vectors founded")
