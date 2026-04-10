from django.db import models


class Material(models.Model):
    """
    Модель материала на складе.
    Используется для поиска по штрих-коду и фиксации приемки.
    """

    name = models.CharField(max_length=255, verbose_name="Наименование")
    width = models.IntegerField(verbose_name="Ширина (мм)")
    weight = models.IntegerField(verbose_name="Вес (кг)")
    barcode = models.CharField(max_length=50, unique=True, verbose_name="Штрих-код")
    is_accepted = models.BooleanField(default=False,verbose_name="Принят на склад")

    def __str__(self):
        return f"{self.name} ({self.barcode})"
