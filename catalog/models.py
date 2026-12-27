from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name='Наименование',
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание',
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']



class Product(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name='Наименование',
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание',
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='Изображение',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Категория',
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена за покупку',
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания',
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата последнего изменения',
    )
    is_published = models.BooleanField(
        default=False,
        verbose_name='Опубликован',
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Владелец',
        null=True,
        blank=True,
    )

    def __str__(self):
        return f'{self.name} ({self.price} руб.)'

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['name','price']
        permissions = [
            ('can_unpublish_product', 'Может отменять публикацию продукта'),
        ]



