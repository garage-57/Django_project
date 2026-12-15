from django.core.management.base import BaseCommand
from catalog.models import Product, Category

class Command(BaseCommand):
    help = 'Удаляет все продукты и категории и добавляет тестовые данные'

    def add_arguments(self, parser):
        parser.add_argument(
            '--no-flush',
            action='store_true',
            help='Не удалять существующие данные перед добавлением',
        )

    def handle(self, *args, **options):
        if not options['no_flush']:
            self.stdout.write('Удаляем старые данные...')
            Product.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.WARNING('Все продукты и категории удалены.'))

        # --- Категории ---
        categories_data = [
            ('Смартфоны', 'Мобильные телефоны'),
            ('Ноутбуки', 'Портативные компьютеры'),
            ('Аксессуары', 'Чехлы, кабели, зарядки'),
        ]
        categories = {}
        for name, description in categories_data:
            id, created = Category.objects.get_or_create(
                name=name,
                defaults={'description': description},
            )
            categories[name] = id
            if created:
                self.stdout.write(f'  + категория: {id.name}')

        # --- Продукты ---
        products_data = [
            ('iPhone 15', 'Смартфон Apple 128GB', 'Смартфоны', '79999.00'),
            ('Samsung Galaxy S24', 'Смартфон Samsung 256GB', 'Смартфоны', '69999.00'),
            ('MacBook Air M3', 'Ноутбук Apple 13"', 'Ноутбуки', '129999.00'),
            ('Чехол silicone', 'Чехол для iPhone 15', 'Аксессуары', '1500.00'),
            ('Зарядка 20W', 'Быстрая зарядка USB-C', 'Аксессуары', '2500.00'),
        ]
        for name, description, id.name, price in products_data:
            product = Product.objects.create(
                name=name,
                description=description,
                category=categories[id.name],
                price=price,
            )
            self.stdout.write(f'  + продукт: {product.name} ({product.price} ₽)')

        self.stdout.write(self.style.SUCCESS(
            f'Готово: {Category.objects.count()} категорий, '
            f'{Product.objects.count()} продуктов.'
        ))

