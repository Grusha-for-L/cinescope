from faker import Faker
import random
import string

fake = Faker(locale='en_US')


class DataGenerator:
    @staticmethod
    def generate_random_password():
        # Разрешенные спецсимволы согласно regex бэкенда (без !)
        safe_specials = "@#$%^&*_+-()[]{}<>/|\"'.,:;?"

        # Все разрешенные символы вместе
        all_allowed = string.ascii_letters + string.digits + safe_specials

        while True:
            # Генерируем пароль длиной 10 символов (попадает в диапазон 8-20)
            pwd = ''.join(random.choices(all_allowed, k=10))

            # Проверяем, что есть хотя бы одна буква и хотя бы одна цифра
            has_letter = any(c.isalpha() for c in pwd)
            has_digit = any(c.isdigit() for c in pwd)

            if has_letter and has_digit:
                return pwd

    @staticmethod
    def generate_random_name():
        return fake.name()

    @staticmethod
    def generate_random_email():
        return fake.email()

    @staticmethod
    def generate_movie_name():
        return fake.sentence(nb_words=3)

    @staticmethod
    def generate_movie_image_url():
        return fake.image_url()

    @staticmethod
    def generate_movie_price():
        return fake.random_int(min=1, max=1000)

    @staticmethod
    def generate_movie_description():
        return fake.paragraph(nb_sentences=2)

    @staticmethod
    def generate_movie_location():
        return fake.random_element(elements=('MSK', 'SPB'))

    @staticmethod
    def generate_movie_published():
        return fake.boolean()

    @staticmethod
    def generate_movie_genre_id():
        return fake.random_int(min=1, max=10)


