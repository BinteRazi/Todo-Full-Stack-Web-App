import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine
from sqlmodel.pool import StaticPool
from contextlib import contextmanager
from typing import Generator

from src.main import app
from src.database.session import get_session, engine as original_engine


@pytest.fixture(name="session")
def session_fixture():
    # Create an in-memory SQLite database for testing
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    SQLModel.metadata.create_all(bind=test_engine)

    def get_test_session():
        with test_engine.begin() as connection:
            # Create a session bound to the test connection
            from sqlmodel import Session
            with Session(bind=connection) as session:
                yield session

    app.dependency_overrides[get_session] = get_test_session

    with test_engine.begin() as connection:
        from sqlmodel import Session
        with Session(bind=connection) as session:
            yield session

    app.dependency_overrides.clear()


@pytest.fixture(name="client")
def client_fixture():
    # Create an in-memory SQLite database for testing
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    SQLModel.metadata.create_all(bind=test_engine)

    def get_test_session():
        with test_engine.begin() as connection:
            # Create a session bound to the test connection
            from sqlmodel import Session
            with Session(bind=connection) as session:
                yield session

    app.dependency_overrides[get_session] = get_test_session
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()