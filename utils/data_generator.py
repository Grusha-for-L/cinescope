from faker import Faker

fake = Faker(locale='en_US')


class DataGenerator:
    @staticmethod
    def generate_random_password():
        return fake.password()

    @staticmethod
    def generate_random_name():
        return fake.name()

    @staticmethod
    def generate_random_email():
        return fake.email()

