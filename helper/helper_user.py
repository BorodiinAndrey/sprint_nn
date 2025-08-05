from faker import Faker


def create_user_email():
    fake = Faker()
    return fake.free_email()

def create_user_password():
    fake = Faker()
    return fake.password()
