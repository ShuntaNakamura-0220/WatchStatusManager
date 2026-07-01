from django.db import models

# Create your models here.
# Category Table
class Category(models.Model):

    class Meta:
        verbose_name = 'Category Table'
        verbose_name_plural = 'Category'
        db_table = 'category'

    name = models.CharField(
        verbose_name='Category',
        max_length=100
    )

    def __str__(self):
        return self.name


# Work Table
class Work(models.Model):

    class Meta:
        verbose_name = 'Work Table'
        verbose_name_plural = 'Work'
        db_table = 'work'

    STATUS_CHOICES = (
        ('', '---------'),
        ('want', 'Want to Watch'),
        ('watching', 'Watching'),
        ('watched', 'Watched'),
    )

    RATING_CHOICES = (
        ('', '---------'),
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    )

    title = models.CharField(
        verbose_name='Title',
        max_length=200
    )

    category = models.ForeignKey(
        Category,
        verbose_name='Category',
        on_delete=models.CASCADE
    )

    status = models.CharField(
        verbose_name='Status',
        max_length=20,
        choices=STATUS_CHOICES,
    )

    rating = models.IntegerField(
        verbose_name='Rating',
        choices=RATING_CHOICES,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title


# Watch Record Table
class WatchRecord(models.Model):

    class Meta:
        verbose_name = 'Watch Record Table'
        verbose_name_plural = 'Watch Record'
        db_table = 'watch_record'

    work = models.ForeignKey(
        Work,
        verbose_name='Work',
        on_delete=models.CASCADE
    )

    watched_date = models.DateField(
        verbose_name='Watched Date'
    )

    def __str__(self):
        return (
            self.work.title +
            ' (' +
            self.watched_date.strftime('%Y/%m/%d') +
            ')'
        )