from lesson21.models import ORMUser, Course
from lesson21.utils import Session, get_all_users_legacy

session = Session()

print(get_all_users_legacy())


orm_users = session.query(ORMUser).all()
print(orm_users)
vasia = session.query(ORMUser).filter_by(name='Vasia').first()
print(vasia)
vasia.age = 73
session.commit()

print(session.query(Course).all())


print(session.query(ORMUser).all())
print(get_all_users_legacy())

