import pytest
from sqlalchemy import text
from database import SessionLocal
from models import Subject


def sync_subject_sequence(session):
    """Синхронизирует sequence для subject_id на случай ручных INSERT с явным ID."""
    session.execute(
        text(
            "SELECT setval("
            "pg_get_serial_sequence('subject', 'subject_id'), "
            "COALESCE((SELECT MAX(subject_id) FROM subject), 1), "
            "true)"
        )
    )
    session.commit()


@pytest.fixture
def db_session():
    """Создаёт сессию SQLAlchemy и удаляет созданные в тесте записи после завершения."""
    session = SessionLocal()
    sync_subject_sequence(session)
    created_ids = []

    yield session, created_ids

    # Очистка созданных данных через SQLAlchemy после выполнения теста
    if created_ids:
        session.query(Subject).filter(Subject.subject_id.in_(created_ids)).delete(
            synchronize_session=False
        )
        session.commit()
    session.close()

