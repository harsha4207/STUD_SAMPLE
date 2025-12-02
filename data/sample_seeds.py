import csv
from pathlib import Path

from app.db.session import engine, SessionLocal
from app.models import base, user, student, exam
from app.core.security import get_password_hash

base.Base.metadata.create_all(bind=engine)

def load_csv(path: Path):
  with path.open() as f:
    return list(csv.DictReader(f))

def seed_users(session):
  if session.query(user.User).count():
    return
  session.add_all([
    user.User(username='admin', hashed_password=get_password_hash('admin123'), role='admin', full_name='Admin One'),
    user.User(username='faculty', hashed_password=get_password_hash('faculty123'), role='faculty', full_name='Faculty One'),
    user.User(username='student', hashed_password=get_password_hash('student123'), role='student', full_name='Student One'),
  ])
  session.commit()


def seed_students(session):
  if session.query(student.Student).count():
    return
  dept_a = load_csv(Path(__file__).resolve().parent / 'deptA.csv')
  dept_b = load_csv(Path(__file__).resolve().parent / 'deptB.csv')
  for idx, record in enumerate(dept_a + dept_b, start=1):
    session.add(student.Student(user_id=3, dept=record['dept'], hall_id='H1', seat_no=f'S-{idx:03d}'))
  session.commit()


def seed_exam(session):
  if session.query(exam.Exam).count():
    return
  session.add(exam.Exam(name='Demo Exam', description='Seeded exam'))
  session.commit()


def main():
  session = SessionLocal()
  seed_users(session)
  seed_students(session)
  seed_exam(session)
  session.close()
  print('Seeded demo data')

if __name__ == '__main__':
  main()
