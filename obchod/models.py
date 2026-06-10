from django.db import models

# Create your models here.
from django.db import models


class Kategorie(models.Model):
    id_kategorie = models.AutoField(primary_key=True)
    nazev = models.CharField(max_length=100)
    popis = models.TextField(blank=True)

    class Meta:
        db_table = 'Kategorie'

    def __str__(self):
        return self.nazev


class Produkt(models.Model):
    id_produkt = models.AutoField(primary_key=True)
    nazev = models.CharField(max_length=150)
    cena = models.DecimalField(max_digits=10, decimal_places=2)
    skladem = models.IntegerField()
    poznamka = models.TextField(blank=True)

    kategorie = models.ForeignKey(
        Kategorie,
        on_delete=models.CASCADE,
        db_column='id_kategorie'
    )

    class Meta:
        db_table = 'Produkty'

    def __str__(self):
        return self.nazev

class Zakaznik(models.Model):
    id_zakaznik = models.AutoField(primary_key=True)
    jmeno = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefon = models.CharField(max_length=20)

    class Meta:
        db_table = 'Zakaznici'

    def __str__(self):
        return self.jmeno

class Objednavka(models.Model):
    id_objednavka = models.AutoField(primary_key=True)

    datum_objednavky = models.DateField()

    zakaznik = models.ForeignKey(
        Zakaznik,
        on_delete=models.CASCADE,
        db_column='id_zakaznik'
    )

    class Meta:
        db_table = 'Objednavky'

    def __str__(self):
        return f'Objednávka {self.id_objednavka}'


class ObjednavkaProdukt(models.Model):

    id = models.AutoField(primary_key=True)

    objednavka = models.ForeignKey(
        Objednavka,
        on_delete=models.CASCADE,
        db_column='id_objednavka'
    )

    produkt = models.ForeignKey(
        Produkt,
        on_delete=models.CASCADE,
        db_column='id_produkt'
    )

    mnozstvi = models.IntegerField()

    class Meta:
        db_table = 'Objednavka_Produkty'

    def __str__(self):
        return f'{self.produkt} - {self.mnozstvi} ks'