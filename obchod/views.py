from django.shortcuts import render, get_object_or_404, redirect
from .models import (
    Produkt,
    Kategorie,
    Zakaznik,
    Objednavka,
    ObjednavkaProdukt,
)

from decimal import Decimal
from datetime import date


def home(request):

    produkty = Produkt.objects.all()

    return render(
        request,
        'obchod/home.html',
        {
            'produkty': produkty
        }
    )


def detail_produktu(request, produkt_id):

    produkt = get_object_or_404(
        Produkt,
        id_produkt=produkt_id
    )

    return render(
        request,
        'obchod/detail.html',
        {
            'produkt': produkt
        }
    )


def seznam_kategorii(request):

    kategorie = Kategorie.objects.all()

    return render(
        request,
        'obchod/kategorie.html',
        {
            'kategorie': kategorie
        }
    )


def pridat_do_kosiku(request, produkt_id):

    kosik = request.session.get('kosik', {})

    produkt_id = str(produkt_id)

    if produkt_id in kosik:
        kosik[produkt_id] += 1
    else:
        kosik[produkt_id] = 1

    request.session['kosik'] = kosik

    return redirect('kosik')


def odebrat_z_kosiku(request, produkt_id):

    kosik = request.session.get('kosik', {})

    produkt_id = str(produkt_id)

    if produkt_id in kosik:
        del kosik[produkt_id]

    request.session['kosik'] = kosik

    return redirect('kosik')


def kosik(request):

    kosik_data = request.session.get('kosik', {})

    produkty = []
    celkem = Decimal('0')

    for produkt_id, mnozstvi in kosik_data.items():

        produkt = Produkt.objects.get(
            id_produkt=int(produkt_id)
        )

        mezisoucet = produkt.cena * mnozstvi

        produkty.append({
            'produkt': produkt,
            'mnozstvi': mnozstvi,
            'mezisoucet': mezisoucet
        })

        celkem += mezisoucet

    return render(
        request,
        'obchod/kosik.html',
        {
            'produkty': produkty,
            'celkem': celkem
        }
    )


def objednat(request):

    kosik = request.session.get('kosik', {})

    if not kosik:
        return redirect('home')

    zakaznik = Zakaznik.objects.first()

    if not zakaznik:
        return redirect('home')

    objednavka = Objednavka.objects.create(
        zakaznik=zakaznik,
        datum_objednavky=date.today()
    )

    for produkt_id, mnozstvi in kosik.items():

        produkt = Produkt.objects.get(
            id_produkt=int(produkt_id)
        )

        ObjednavkaProdukt.objects.create(
            objednavka=objednavka,
            produkt=produkt,
            mnozstvi=mnozstvi
        )

    request.session['kosik'] = {}

    return render(
        request,
        'obchod/hotovo.html'
    )

def produkty_podle_kategorie(request, kategorie_id):

    kategorie = get_object_or_404(
        Kategorie,
        id_kategorie=kategorie_id
    )

    produkty = Produkt.objects.filter(
        kategorie=kategorie
    )

    return render(
        request,
        'obchod/produkty_kategorie.html',
        {
            'kategorie': kategorie,
            'produkty': produkty
        }
    )