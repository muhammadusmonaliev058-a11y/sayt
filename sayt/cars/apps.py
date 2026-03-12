from django.apps import AppConfig


class CarsConfig(AppConfig):
    # Тип автоматического ID
    default_auto_field = 'django.db.models.BigAutoField'

    # Имя приложения (должно совпадать с папкой)
    name = 'cars'

    # Красивое название в админке
    verbose_name = 'Car Catalog'

    # Код выполняется при запуске Django
    def ready(self):
        print("Cars application loaded successfully 🚗")