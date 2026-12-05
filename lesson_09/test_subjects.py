import uuid
from models import Subject


def test_add_subject(db_session):
    """Тест добавления нового предмета в БД и проверки его наличия."""
    session, created_ids = db_session
    unique_title = f"Subject_{uuid.uuid4().hex[:8]}"

    new_subject = Subject(subject_title=unique_title)
    session.add(new_subject)
    session.commit()
    session.refresh(new_subject)

    created_ids.append(new_subject.subject_id)

    session.expire_all()
    saved_subject = (
        session.query(Subject)
        .filter_by(subject_id=new_subject.subject_id)
        .first()
    )

    assert saved_subject is not None
    assert saved_subject.subject_title == unique_title


def test_update_subject(db_session):
    """Тест изменения существующего предмета в БД и проверки обновлённых данных."""
    session, created_ids = db_session
    initial_title = f"Initial_{uuid.uuid4().hex[:8]}"
    updated_title = f"Updated_{uuid.uuid4().hex[:8]}"

    subject = Subject(subject_title=initial_title)
    session.add(subject)
    session.commit()
    session.refresh(subject)
    created_ids.append(subject.subject_id)

    subject.subject_title = updated_title
    session.commit()

    session.expire_all()
    updated_subject = (
        session.query(Subject)
        .filter_by(subject_id=subject.subject_id)
        .first()
    )

    assert updated_subject is not None
    assert updated_subject.subject_title == updated_title


def test_delete_subject(db_session):
    """Тест удаления существующего предмета из БД и проверки его отсутствия."""
    session, created_ids = db_session
    unique_title = f"ToDelete_{uuid.uuid4().hex[:8]}"

    subject = Subject(subject_title=unique_title)
    session.add(subject)
    session.commit()
    session.refresh(subject)

    target_id = subject.subject_id
    created_ids.append(target_id)

    session.delete(subject)
    session.commit()

    session.expire_all()
    deleted_subject = (
        session.query(Subject)
        .filter_by(subject_id=target_id)
        .first()
    )

    assert deleted_subject is None
