from utils.data_generator import DataGenerator

def get_new_movie_payload():
    return {
        "name": DataGenerator.generate_movie_name(),
        "imageUrl": DataGenerator.generate_movie_image_url(),
        "price": DataGenerator.generate_movie_price(),
        "description": DataGenerator.generate_movie_description(),
        "location": DataGenerator.generate_movie_location(),
        "published": DataGenerator.generate_movie_published(),
        "genreId": DataGenerator.generate_movie_genre_id()
    }