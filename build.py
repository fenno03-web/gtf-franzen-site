#!/usr/bin/env python3
"""Bouwt de GTF Franzen site (NL, DE, EN) uit gedeelde onderdelen. Draai: python3 build.py"""
import hashlib
import json
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent

# ---------------------------------------------------------------- Gegevens
# Lege waarden worden niet getoond op de site.
MAIL = 'info@franzenbocholtz.nl'   # algemeen adres, wordt doorgestuurd
TEL = ''                            # bijv. '+31612345678'
TEL_TXT = ''                        # bijv. '+31 6 12 34 56 78'
STRAAT, POSTCODE, PLAATS = 'Pastoor Neujeanstraat 5', '6351 GK', 'Bocholtz'
INSTA = ''                          # volledige link, bijv. 'https://www.instagram.com/...'
FACEBOOK = ''
# Zet op het eigen domein zodra het aan GitHub Pages hangt
BASE = 'https://fenno03-web.github.io/gtf-franzen-site/'

LANGS = ('nl', 'de', 'en')
PREFIX = {'nl': '', 'de': 'de/', 'en': 'en/'}
LOCALE = {'nl': 'nl_NL', 'de': 'de_DE', 'en': 'en_GB'}
TAAL = {'nl': 'Nederlands', 'de': 'Deutsch', 'en': 'English'}


def ver(path):
    return hashlib.md5((ROOT / path).read_bytes()).hexdigest()[:8]


# Bestandsnaam per pagina en taal
SLUG = {
    'home':      {'nl': 'index.html', 'de': 'index.html', 'en': 'index.html'},
    'geluid':    {'nl': 'geluid.html', 'de': 'ton.html', 'en': 'sound.html'},
    'omroep':    {'nl': 'omroep-100v.html', 'de': '100v-ela-anlage-mieten.html', 'en': '100v-pa-system-hire.html'},
    'licht':     {'nl': 'licht-en-video.html', 'de': 'licht-und-video.html', 'en': 'lighting-and-video.html'},
    'stroom':    {'nl': 'stroom-en-infra.html', 'de': 'strom-und-infrastruktur.html', 'en': 'power-and-infrastructure.html'},
    'verhuur':   {'nl': 'verhuur.html', 'de': 'verleih.html', 'en': 'rental.html'},
    'projecten': {'nl': 'projecten.html', 'de': 'projekte.html', 'en': 'projects.html'},
    'nieuws':    {'nl': 'nieuws.html', 'de': 'aktuelles.html', 'en': 'news.html'},
    'over':      {'nl': 'over-ons.html', 'de': 'ueber-uns.html', 'en': 'about.html'},
    'contact':   {'nl': 'contact.html', 'de': 'kontakt.html', 'en': 'contact.html'},
}
DIENSTEN = ('geluid', 'omroep', 'licht', 'stroom')

# ---------------------------------------------------------------- Teksten van de interface
UI = {
    'nl': {
        'skip': 'Naar de inhoud', 'menu': 'Menu', 'contact': 'Contact', 'cta': 'Offerte aanvragen', 'werk': 'Bekijk projecten',
        'nav': {'geluid': 'Geluid', 'omroep': 'Omroep', 'licht': 'Licht en video', 'stroom': 'Stroom en infra',
                'verhuur': 'Verhuur', 'projecten': 'Projecten', 'nieuws': 'Nieuws', 'over': 'Over ons'},
        'diensten': 'Diensten', 'meer': 'Meer', 'adres': 'Adres', 'taal': 'Taal', 'mail': 'E-mail', 'tel': 'Telefoon',
        'privacy': 'Privacy', 'krijgt': 'Wat u krijgt', 'materiaal': 'Wij werken met', 'faq': 'Veelgestelde vragen',
        'naar_verhuur': 'Naar de verhuurcatalogus', 'lees': 'Meer over', 'lees_art': 'Lees verder', 'terug': 'Alle nieuws', 'werkgebied': 'Nederland, België en Duitsland',
        'ook': 'Wij doen ook:', 'alle_proj': 'Alle projecten', 'alle_nieuws': 'Alle nieuws',
        'cta_kop': 'Vertel ons wat u van plan bent', 'cta_txt': 'Een datum, een locatie en een idee zijn genoeg. Wij denken mee over wat er nodig is en sturen u een offerte op maat.',
        'onderwerp': 'Aanvraag via de website', 'foot': 'Geluid, omroep, licht, video en stroom voor evenementen. Familiebedrijf uit Bocholtz, sinds de jaren zestig.',
        'credit': 'Foto: Highlite', 'home': 'Home', 'prijs': 'Prijzen op aanvraag',
    },
    'de': {
        'skip': 'Zum Inhalt', 'menu': 'Menü', 'contact': 'Kontakt', 'cta': 'Angebot anfragen', 'werk': 'Projekte ansehen',
        'nav': {'geluid': 'Ton', 'omroep': 'Beschallung', 'licht': 'Licht und Video', 'stroom': 'Strom und Infra',
                'verhuur': 'Verleih', 'projecten': 'Projekte', 'nieuws': 'Aktuelles', 'over': 'Über uns'},
        'diensten': 'Leistungen', 'meer': 'Mehr', 'adres': 'Adresse', 'taal': 'Sprache', 'mail': 'E-Mail', 'tel': 'Telefon',
        'privacy': 'Datenschutz (NL)', 'krijgt': 'Das bekommen Sie', 'materiaal': 'Wir arbeiten mit', 'faq': 'Häufige Fragen',
        'naar_verhuur': 'Zum Mietkatalog', 'lees': 'Mehr über', 'lees_art': 'Weiterlesen', 'terug': 'Alle Neuigkeiten', 'werkgebied': 'Niederlande, Belgien und Deutschland',
        'ook': 'Wir machen auch:', 'alle_proj': 'Alle Projekte', 'alle_nieuws': 'Alle Neuigkeiten',
        'cta_kop': 'Erzählen Sie uns, was Sie vorhaben', 'cta_txt': 'Ein Datum, ein Ort und eine Idee reichen. Wir überlegen mit, was gebraucht wird, und schicken Ihnen ein passendes Angebot.',
        'onderwerp': 'Anfrage über die Website', 'foot': 'Ton, Beschallung, Licht, Video und Strom für Veranstaltungen. Familienunternehmen aus Bocholtz (NL), seit den sechziger Jahren.',
        'credit': 'Foto: Highlite', 'home': 'Start', 'prijs': 'Preise auf Anfrage',
    },
    'en': {
        'skip': 'Skip to content', 'menu': 'Menu', 'contact': 'Contact', 'cta': 'Request a quote', 'werk': 'See projects',
        'nav': {'geluid': 'Sound', 'omroep': 'Public address', 'licht': 'Lighting and video', 'stroom': 'Power and infra',
                'verhuur': 'Rental', 'projecten': 'Projects', 'nieuws': 'News', 'over': 'About'},
        'diensten': 'Services', 'meer': 'More', 'adres': 'Address', 'taal': 'Language', 'mail': 'Email', 'tel': 'Phone',
        'privacy': 'Privacy (NL)', 'krijgt': 'What you get', 'materiaal': 'We work with', 'faq': 'Frequently asked questions',
        'naar_verhuur': 'See the rental catalogue', 'lees': 'More about', 'lees_art': 'Read more', 'terug': 'All news', 'werkgebied': 'The Netherlands, Belgium and Germany',
        'ook': 'We also do:', 'alle_proj': 'All projects', 'alle_nieuws': 'All news',
        'cta_kop': 'Tell us what you have in mind', 'cta_txt': 'A date, a location and an idea are enough. We help work out what is needed and send you a tailored quote.',
        'onderwerp': 'Enquiry via the website', 'foot': 'Sound, public address, lighting, video and power for events. Family business from Bocholtz (NL), since the sixties.',
        'credit': 'Photo: Highlite', 'home': 'Home', 'prijs': 'Prices on request',
    },
}

# ---------------------------------------------------------------- Diensten
# Schrijf altijd vanuit "wij". Geen masten, geen merken van hoorns, niets over het inhuren van aggregaten.
DIENST = {
    'geluid': {
        'home': 'console.jpg', 'hero': 'console2.jpg', 'strip': ['linearray2.jpg', 'odin.jpg', 'dynacord.jpg'],
        'gear': ['d&b audiotechnik E8', 'Dynacord Cobra 4', 'Dynacord Madras M18', 'Soundcraft Vi1', 'Bose 802'],
        'nl': {
            'titel': 'Geluid', 'seo': ('Geluid voor evenementen | GTF Franzen',
                                       'Wij verzorgen geluid voor festivals, tenten en podia in Nederland, België en Duitsland. Line arrays, monitoring en onze eigen technici.'),
            'kort': 'Voor tenten, zalen en festivalpodia. Met een technicus van ons achter de mengtafel.',
            'sub': 'Line arrays, monitoring en bediening voor podia, tenten en terreinen.',
            'lead': 'Met geluid zijn we ooit begonnen, en we doen het nog altijd het liefst.',
            'tekst': ['We werken met systemen van d&amp;b audiotechnik en Dynacord en mixen op een Soundcraft Vi1. Vooraf stemmen we het systeem af op de ruimte en het programma. Tijdens het evenement staat een van onze technici achter de tafel, tot en met de laatste act.'],
            'krijg': ['Line arrays, subs en fills', 'Monitoring voor podium en DJ', 'Draadloze microfoons en headsets', 'Bediening door onze eigen technici'],
        },
        'de': {
            'titel': 'Ton', 'seo': ('Ton für Veranstaltungen | GTF Franzen',
                                    'Wir liefern Ton für Festivals, Zelte und Bühnen in Deutschland, den Niederlanden und Belgien. Line Arrays, Monitoring und eigene Techniker.'),
            'kort': 'Für Zelte, Säle und Festivalbühnen. Mit einem Techniker von uns am Mischpult.',
            'sub': 'Line Arrays, Monitoring und Betreuung für Bühnen, Zelte und Gelände.',
            'lead': 'Mit Ton haben wir einmal angefangen, und wir machen es immer noch am liebsten.',
            'tekst': ['Wir arbeiten mit Systemen von d&amp;b audiotechnik und Dynacord und mischen auf einem Soundcraft Vi1. Vorab stimmen wir die Anlage auf Raum und Programm ab. Während der Veranstaltung steht einer unserer Techniker am Pult, bis zum letzten Act.'],
            'krijg': ['Line Arrays, Subwoofer und Fills', 'Monitoring für Bühne und DJ', 'Funkmikrofone und Headsets', 'Betreuung durch eigene Techniker'],
        },
        'en': {
            'titel': 'Sound', 'seo': ('Sound for events | GTF Franzen',
                                      'We provide sound for festivals, tents and stages in the Netherlands, Belgium and Germany. Line arrays, monitoring and our own engineers.'),
            'kort': 'For tents, halls and festival stages. With one of our engineers at the mixing desk.',
            'sub': 'Line arrays, monitoring and operation for stages, tents and sites.',
            'lead': 'Sound is where we once started, and it is still what we like doing most.',
            'tekst': ['We work with systems from d&amp;b audiotechnik and Dynacord and mix on a Soundcraft Vi1. Beforehand we tune the system to the venue and the programme. During the event one of our engineers is at the desk, right through to the last act.'],
            'krijg': ['Line arrays, subs and fills', 'Monitoring for stage and DJ', 'Wireless microphones and headsets', 'Operation by our own engineers'],
        },
    },
    'omroep': {
        'home': 'hoorns-zw.jpg', 'hero': 'amstel-hoorn-zw.jpg', 'strip': ['ols-zw.jpg', 'stack.jpg'],
        'hero_alt': {'nl': 'Omroephoorn met de opdruk FRANZEN BOCHOLTZ naast een vlag van de Amstel Gold Race', 'de': 'Hornlautsprecher mit der Aufschrift FRANZEN BOCHOLTZ neben einer Fahne des Amstel Gold Race', 'en': 'Horn speaker reading FRANZEN BOCHOLTZ next to an Amstel Gold Race flag'},
        'gear': ['300+ hoorns', '100V', 'Terreinen', 'Parcoursen', 'Jurywagens'],
        'gear_t': {'de': ['300+ Hörner', '100 Volt', 'Gelände', 'Strecken', 'Jurywagen'], 'en': ['300+ horns', '100V', 'Sites', 'Race routes', 'Jury vehicles']},
        'nl': {
            'titel': 'Omroep', 'seo': ('100V omroepinstallatie huren | Omroep voor evenementen | GTF Franzen',
                                       'Wij verhuren en verzorgen 100V-omroep met meer dan 300 eigen hoorns. Voor schuttersfeesten, wielerkoersen, optochten en grote terreinen in Nederland, België en Duitsland.'),
            'kort': '100V-omroep over hele terreinen en parcoursen, met meer dan 300 eigen hoorns.',
            'sub': '100V-omroep huren, met meer dan 300 eigen hoorns. Voor terreinen, parcoursen en optochten.',
            'lead': 'Van omroep kennen ze ons in Limburg al generaties. Op onze hoorns staat FRANZEN BOCHOLTZ.',
            'tekst': ['We hebben meer dan 300 eigen hoorns, met de versterkers, microfoons en bekabeling die erbij horen. We bepalen samen met u waar ze moeten hangen, bouwen op en verzorgen de omroep als u dat wilt. Op het Oud Limburgs Schuttersfeest hingen er meer dan 140, langs de Amstel Gold Race hangen ze langs het parcours.'],
            'krijg': ['100V-omroep over grote terreinen en lange routes', 'Omroep op jurywagens en mobiele omroep', 'Omroep voor optochten en wielerkoersen', 'Microfoons voor speaker en presentator'],
            'faq': [('Kan ik bij jullie een 100V-omroepinstallatie huren?', 'Ja. We verhuren complete 100V-omroep uit eigen voorraad: hoorns, versterkers, microfoons en bekabeling. Meestal bouwen we zelf op, zodat u zeker weet dat alles werkt.'),
                    ('Wat is 100V-omroep?', 'Een systeem waarmee u veel hoorns via lange kabels op één versterker aansluit. Betrouwbaar en geschikt voor grote terreinen, routes en gebouwen.'),
                    ('Hoeveel hoorns kunnen jullie plaatsen?', 'We hebben er meer dan 300. Hoeveel er nodig zijn, hangt af van het terrein. Op het Oud Limburgs Schuttersfeest hingen er meer dan 140.'),
                    ('Doen jullie ook omroep op jurywagens?', 'Ja. Op schuttersfeesten zoals het OLS reden meerdere jurywagens met onze omroep.'),
                    ('Waar werken jullie?', 'Vanuit Bocholtz in heel Nederland, België en Duitsland. Aken, Luik en Maastricht liggen om de hoek.'),
                    ('Wat kost het?', 'Dat hangt af van het aantal hoorns, de afstanden en de duur. U krijgt altijd een offerte op maat.')],
        },
        'de': {
            'titel': 'Beschallung', 'seo': ('100-Volt-ELA-Anlage mieten | Beschallung für Veranstaltungen | GTF Franzen',
                                            'Wir vermieten und betreuen 100-Volt-ELA-Anlagen mit über 300 eigenen Hornlautsprechern. Für Schützenfeste, Radrennen, Umzüge und große Gelände, direkt an der Grenze bei Aachen.'),
            'kort': '100-Volt-Beschallung über ganze Gelände und Strecken, mit über 300 eigenen Hörnern.',
            'sub': '100-Volt-ELA-Anlagen mieten, mit über 300 eigenen Hörnern. Für Gelände, Strecken und Umzüge.',
            'lead': 'Für Beschallung kennt man uns in Limburg seit Generationen. Auf unseren Hörnern steht FRANZEN BOCHOLTZ.',
            'tekst': ['Wir haben über 300 eigene Hornlautsprecher, dazu Verstärker, Mikrofone und Verkabelung. Wir planen mit Ihnen, wo sie hängen, bauen auf und übernehmen auf Wunsch die Betreuung. Entlang der Strecke des Amstel Gold Race sorgen sie dafür, dass das Publikum hört, was im Rennen passiert.'],
            'krijg': ['100-Volt-Beschallung über große Gelände und lange Strecken', 'Beschallung auf Jurywagen und mobil', 'Beschallung für Umzüge und Radrennen', 'Mikrofone für Sprecher und Moderation'],
            'faq': [('Kann ich bei Ihnen eine 100-Volt-ELA-Anlage mieten?', 'Ja. Wir vermieten komplette 100-Volt-Anlagen aus eigenem Bestand: Hornlautsprecher, Verstärker, Mikrofone und Kabel. In der Regel bauen wir selbst auf, damit sicher alles funktioniert.'),
                    ('Was ist eine 100-Volt-ELA-Anlage?', 'Eine Anlage, bei der viele Lautsprecher über lange Kabel an einem Verstärker hängen. Zuverlässig und ideal für große Gelände, Strecken und Gebäude.'),
                    ('Kommen Sie auch nach Deutschland?', 'Ja. Bocholtz liegt direkt an der Grenze, wenige Minuten von Aachen. Wir arbeiten regelmäßig in Deutschland.'),
                    ('Was kostet die Miete?', 'Das hängt von der Anzahl der Hörner, den Entfernungen und der Dauer ab. Sie bekommen immer ein Angebot.')],
        },
        'en': {
            'titel': 'Public address', 'seo': ('100V PA system hire | Public address for events | GTF Franzen',
                                               'We hire out and run 100V public address systems with more than 300 horn speakers of our own. For festivals, cycling races, parades and large sites, near Aachen, Liège and Maastricht.'),
            'kort': '100V public address across whole sites and race routes, with more than 300 horns of our own.',
            'sub': '100V public address hire, with more than 300 horns of our own. For sites, race routes and parades.',
            'lead': 'In Limburg we have been known for public address for generations. Our horns read FRANZEN BOCHOLTZ.',
            'tekst': ['We own more than 300 horn speakers, plus the amplifiers, microphones and cabling that go with them. We work out with you where they need to hang, set everything up and run it if you like. Along the Amstel Gold Race course they make sure the crowd hears what is happening in the race.'],
            'krijg': ['100V PA across large sites and long routes', 'PA on jury vehicles and mobile PA', 'PA for parades and cycling races', 'Microphones for announcers and presenters'],
            'faq': [('Can I hire a 100V public address system from you?', 'Yes. We hire out complete 100V systems from our own stock: horns, amplifiers, microphones and cabling. We usually set up ourselves so you know everything works.'),
                    ('What is a 100V public address system?', 'A system where many speakers run to one amplifier over long cables. Reliable and ideal for large sites, routes and buildings.'),
                    ('Where do you work?', 'From Bocholtz across the Netherlands, Belgium and Germany. Aachen, Liège and Maastricht are all close by.'),
                    ('How much does it cost?', 'That depends on the number of horns, the distances and the duration. You always get a tailored quote.')],
        },
    },
    'licht': {
        'home': 'sc-wit.jpg', 'hero': 'sc-04.jpg', 'strip': ['sc-26.jpg', 'moving-rood.jpg', 'sc-24.jpg'],
        'gear': ['Infinity Furion S601', 'Showtec Polar 340', 'Shark The Meg Beam One', 'Helix S5000', 'DMT Pixelmesh LED'],
        'credit': True, 'matrix': True,
        'nl': {
            'titel': 'Licht en video', 'seo': ('Licht, video en LED-wanden voor evenementen | GTF Franzen',
                                               'Wij verzorgen podiumlicht, siteverlichting en LED-wanden voor festivals en evenementen in Nederland, België en Duitsland. Samen met MATRIX E.I.L.'),
            'kort': 'Podiumlicht, siteverlichting en LED-wanden, ontworpen voor uw programma en live bediend.',
            'sub': 'Podiumlicht, siteverlichting en LED-wanden. Ontworpen voor uw programma en live bediend.',
            'lead': 'Goed licht maakt van een tent een podium, en houdt een terrein in het donker overzichtelijk.',
            'tekst': ['Van een podium vol moving heads, beams en strobes tot de verlichting van een heel terrein. Met onze LED-wanden laten we visuals, sponsors of livebeelden zien.'],
            'krijg': ['Lichtontwerp en programmering', 'Moving heads, washes, beams en strobes', 'Siteverlichting', 'LED-wanden en visuals'],
        },
        'de': {
            'titel': 'Licht und Video', 'seo': ('Licht, Video und LED-Wände für Veranstaltungen | GTF Franzen',
                                                'Wir liefern Bühnenlicht, Geländebeleuchtung und LED-Wände für Festivals und Veranstaltungen in Deutschland, den Niederlanden und Belgien. Zusammen mit MATRIX E.I.L.'),
            'kort': 'Bühnenlicht, Geländebeleuchtung und LED-Wände. Geplant für Ihr Programm und live gefahren.',
            'sub': 'Bühnenlicht, Geländebeleuchtung und LED-Wände. Geplant für Ihr Programm und live gefahren.',
            'lead': 'Gutes Licht macht aus einem Zelt eine Bühne und hält ein Gelände im Dunkeln übersichtlich.',
            'tekst': ['Von der Bühne voller Moving Heads, Beams und Strobes bis zur Beleuchtung eines ganzen Geländes. Auf unseren LED-Wänden zeigen wir Visuals, Sponsoren oder Live-Bilder.'],
            'krijg': ['Lichtplanung und Programmierung', 'Moving Heads, Washes, Beams und Strobes', 'Geländebeleuchtung', 'LED-Wände und Visuals'],
        },
        'en': {
            'titel': 'Lighting and video', 'seo': ('Lighting, video and LED walls for events | GTF Franzen',
                                                   'We provide stage lighting, site lighting and LED walls for festivals and events in the Netherlands, Belgium and Germany. Together with MATRIX E.I.L.'),
            'kort': 'Stage lighting, site lighting and LED walls. Designed for your programme and run live.',
            'sub': 'Stage lighting, site lighting and LED walls. Designed for your programme and run live.',
            'lead': 'Good lighting turns a tent into a stage, and keeps a site easy to find your way around after dark.',
            'tekst': ['From a stage full of moving heads, beams and strobes to lighting across an entire site. On our LED walls we show visuals, sponsors or live footage.'],
            'krijg': ['Lighting design and programming', 'Moving heads, washes, beams and strobes', 'Site lighting', 'LED walls and visuals'],
        },
    },
    'stroom': {
        'home': 'sc-22.jpg', 'hero': 'sc-06.jpg', 'strip': ['rack.jpg', 'sc-22.jpg', 'sc-21.jpg'],
        'credit': True,
        'gear': ['Stroomplan', 'Stroomverdeling', 'Truss', 'Rigging', 'Glasvezel', 'Art-Net'],
        'gear_t': {'de': ['Stromplan', 'Stromverteilung', 'Traversen', 'Rigging', 'Glasfaser', 'Art-Net'],
                   'en': ['Power plan', 'Power distribution', 'Truss', 'Rigging', 'Fibre', 'Art-Net']},
        'nl': {
            'titel': 'Stroom en infra', 'seo': ('Stroom, truss en infra voor evenementen | GTF Franzen',
                                                'Wij maken het stroomplan, verzorgen de stroomverdeling en bouwen truss en rigging voor festivals en buitenevenementen in Nederland, België en Duitsland.'),
            'kort': 'Stroomplan, verdeling over het terrein, truss en rigging. Zodat alles de hele dag blijft draaien.',
            'sub': 'Stroomplan, stroomverdeling, truss en rigging. Zodat alles op het terrein de hele dag blijft draaien.',
            'lead': 'Zonder stroom gebeurt er op een terrein niets. Daarom regelen wij die als eerste.',
            'tekst': ['We maken het stroomplan, regelen de stroom en verzorgen de verdeling over het hele terrein. Daarnaast bouwen we truss en rigging voor podia en lichtplannen, en leggen we het netwerk aan voor geluid, licht en video.'],
            'krijg': ['Stroomplan en stroomverdeling', 'Aansluitingen voor podium, bars en standhouders', 'Truss en rigging', 'Glasvezel- en datanetwerk'],
        },
        'de': {
            'titel': 'Strom und Infra', 'seo': ('Strom, Traversen und Infrastruktur für Veranstaltungen | GTF Franzen',
                                                'Wir erstellen den Stromplan, übernehmen die Stromverteilung und bauen Traversen und Rigging für Festivals und Open-Air-Veranstaltungen.'),
            'kort': 'Stromplan, Verteilung über das Gelände, Traversen und Rigging. Damit den ganzen Tag alles läuft.',
            'sub': 'Stromplan, Stromverteilung, Traversen und Rigging. Damit auf dem Gelände den ganzen Tag alles läuft.',
            'lead': 'Ohne Strom passiert auf einem Gelände nichts. Deshalb kümmern wir uns darum zuerst.',
            'tekst': ['Wir erstellen den Stromplan, organisieren den Strom und übernehmen die Verteilung über das ganze Gelände. Außerdem bauen wir Traversen und Rigging für Bühnen und Lichtpläne und legen das Netzwerk für Ton, Licht und Video.'],
            'krijg': ['Stromplan und Stromverteilung', 'Anschlüsse für Bühne, Bars und Aussteller', 'Traversen und Rigging', 'Glasfaser- und Datennetz'],
        },
        'en': {
            'titel': 'Power and infra', 'seo': ('Power, truss and infrastructure for events | GTF Franzen',
                                                'We make the power plan, handle power distribution and build truss and rigging for festivals and outdoor events.'),
            'kort': 'Power plan, distribution across the site, truss and rigging. So everything keeps running all day.',
            'sub': 'Power plan, power distribution, truss and rigging. So everything on site keeps running all day.',
            'lead': 'Without power, nothing happens on a site. So that is what we sort out first.',
            'tekst': ['We make the power plan, arrange the power and handle distribution across the whole site. We also build truss and rigging for stages and lighting rigs, and lay the network for sound, lighting and video.'],
            'krijg': ['Power plan and distribution', 'Connections for stage, bars and vendors', 'Truss and rigging', 'Fibre and data network'],
        },
    },
}

MATRIX = 'https://fenno03-web.github.io/matrix-eil-site/'
MATRIX_TXT = {
    'nl': ('Samen met MATRIX E.I.L.', 'Voor lichtontwerp, LED en visuals werken we samen met MATRIX E.I.L. uit Bocholtz.', 'Naar MATRIX E.I.L.'),
    'de': ('Zusammen mit MATRIX E.I.L.', 'Für Lichtdesign, LED und Visuals arbeiten wir mit MATRIX E.I.L. aus Bocholtz zusammen.', 'Zu MATRIX E.I.L.'),
    'en': ('Together with MATRIX E.I.L.', 'For lighting design, LED and visuals we work together with MATRIX E.I.L. from Bocholtz.', 'Visit MATRIX E.I.L.'),
}

# ---------------------------------------------------------------- Projecten
# Bij ZLF nooit "volledige productie" schrijven: GTF deed daar de techniek.
PROJECTEN = [
    {'naam': 'ZLF', 'jaar': '2025', 'img': None,
     'nl': 'Stroom en infra, licht, geluid, video, siteverlichting en omroep', 'de': 'Strom und Infra, Licht, Ton, Video, Geländebeleuchtung und Beschallung', 'en': 'Power and infra, lighting, sound, video, site lighting and public address'},
    {'naam': 'Amstel Gold Race', 'jaar': '2025 — 2026', 'img': 'amstel.jpg',
     'nl': 'Omroep langs het parcours', 'de': 'Beschallung entlang der Strecke', 'en': 'Public address along the course'},
    {'naam': 'Oud Limburgs Schuttersfeest', 'jaar': '2024', 'img': 'ols.jpg',
     'nl': 'Omroep over het terrein en op de jurywagens', 'de': 'Beschallung über das Gelände und auf den Jurywagen', 'en': 'Public address across the site and on the jury vehicles'},
    {'naam': {'nl': 'Sportclub’25 · 100 jaar', 'de': 'Sportclub’25 · 100 Jahre', 'en': 'Sportclub’25 · 100 years'}, 'jaar': '2025', 'img': 'sc-goud.jpg',
     'nl': 'Live productie', 'de': 'Live-Produktion', 'en': 'Live production'},
    {'naam': 'BVV Kalk aan de Books', 'jaar': '—', 'img': None,
     'nl': 'Live productie', 'de': 'Live-Produktion', 'en': 'Live production'},
    {'naam': 'CV De Pankes', 'jaar': '—', 'img': None,
     'nl': 'Live productie', 'de': 'Live-Produktion', 'en': 'Live production'},
]

# ---------------------------------------------------------------- Uit het magazijn (eigen voorraad, november 2026)
UITGELICHT = [('300+', {'nl': 'Omroephoorns', 'de': 'Hornlautsprecher', 'en': 'Horn speakers'}, {'nl': 'Omroep · 100V', 'de': 'Beschallung · 100 V', 'en': 'Public address · 100V'}),
              ('32×', 'Bose 802', 'Audio'), ('24×', 'DMT Pixelmesh E12.5', 'Video · LED'), ('14×', 'Showtec Polar 340 WashFX', {'nl': 'Licht', 'de': 'Licht', 'en': 'Lighting'}),
              ('12×', 'Helix S5000 Q4', {'nl': 'Licht', 'de': 'Licht', 'en': 'Lighting'}), ('8×', 'd&amp;b audiotechnik E8', 'Audio'),
              ('8×', 'Dynacord Madras M18', 'Audio · sub'), ('4×', 'Infinity Furion S601', {'nl': 'Licht · profile', 'de': 'Licht · Profiler', 'en': 'Lighting · profile'}),
              ('1×', 'Soundcraft Vi1', 'Audio · FOH')]

# Verhuurcatalogus: selectie uit de eigen voorraad (zonder kabels, kleine accessoires en flightcases)
CATALOGUS = [
    ('omroep', 'stack.jpg', {'nl': 'Omroep', 'de': 'Beschallung', 'en': 'Public address'}, [
        ({'nl': 'Omroephoorns', 'de': 'Hornlautsprecher', 'en': 'Horn speakers'}, {'nl': 'Meer dan 300 stuks', 'de': 'Über 300 Stück', 'en': 'More than 300'}),
        ({'nl': '100V-versterkers', 'de': '100-V-Verstärker', 'en': '100V amplifiers'}, {'nl': 'Voor omroep over lange afstanden', 'de': 'Für Beschallung über lange Strecken', 'en': 'For PA over long distances'}),
        ({'nl': 'Speakermicrofoons', 'de': 'Sprechermikrofone', 'en': 'Announcer microphones'}, {'nl': 'Voor speaker en jury', 'de': 'Für Sprecher und Jury', 'en': 'For announcers and judges'})]),
    ('geluid', 'odin.jpg', {'nl': 'Geluid', 'de': 'Ton', 'en': 'Sound'}, [
        ('d&amp;b audiotechnik E8', {'nl': 'Fullrange-luidspreker', 'de': 'Fullrange-Lautsprecher', 'en': 'Full-range loudspeaker'}),
        ('Dynacord Cobra 4', {'nl': 'Top, PWH en FAR, met amprack', 'de': 'Top, PWH und FAR, mit Amp-Rack', 'en': 'Top, PWH and FAR, with amp rack'}),
        ('Dynacord Cobra 2', {'nl': 'Subs met amprack', 'de': 'Subwoofer mit Amp-Rack', 'en': 'Subs with amp rack'}),
        ('Dynacord Madras M18', {'nl': 'Subwoofer', 'de': 'Subwoofer', 'en': 'Subwoofer'}),
        ('Dynacord Madras M15 / M212', {'nl': 'Fullrange', 'de': 'Fullrange', 'en': 'Full-range'}),
        ('Bose 802', {'nl': 'Compacte luidspreker', 'de': 'Kompaktlautsprecher', 'en': 'Compact loudspeaker'}),
        ('Dynacord M12 / AM12', {'nl': 'Podiummonitor', 'de': 'Bühnenmonitor', 'en': 'Stage monitor'}),
        ('ODIN SF-12A / SF-15A', {'nl': 'Sidefill', 'de': 'Sidefill', 'en': 'Side fill'}),
        ('Soundcraft Vi1', {'nl': 'Digitale mengtafel met glasvezel-stagebox', 'de': 'Digitalpult mit Glasfaser-Stagebox', 'en': 'Digital console with fibre stagebox'}),
        ({'nl': 'Sennheiser draadloos', 'de': 'Sennheiser Funk', 'en': 'Sennheiser wireless'}, {'nl': 'Microfoons, headsets en antennes', 'de': 'Mikrofone, Headsets und Antennen', 'en': 'Microphones, headsets and antennas'}),
        ({'nl': 'BSS DI-boxen', 'de': 'BSS DI-Boxen', 'en': 'BSS DI boxes'}, {'nl': 'DI', 'de': 'DI', 'en': 'DI'}),
        ('Showgear MAT-350', {'nl': 'Line-array-toren', 'de': 'Line-Array-Turm', 'en': 'Line array tower'})]),
    ('licht', 'sc-27.jpg', {'nl': 'Licht', 'de': 'Licht', 'en': 'Lighting'}, [
        ('Infinity Furion S601 / S201', {'nl': 'Profile moving heads', 'de': 'Profile Moving Heads', 'en': 'Profile moving heads'}),
        ('Showtec Shark The Meg Beam One', {'nl': 'Beam', 'de': 'Beam', 'en': 'Beam'}),
        ('Showtec Polar 340 WashFX', {'nl': 'Wash moving head', 'de': 'Wash Moving Head', 'en': 'Wash moving head'}),
        ('Showtec Polar 300 Hybrid', {'nl': 'Hybride moving head', 'de': 'Hybrid Moving Head', 'en': 'Hybrid moving head'}),
        ('Showtec Phantom 3R Hybrid', {'nl': 'Hybride moving head', 'de': 'Hybrid Moving Head', 'en': 'Hybrid moving head'}),
        ('Showtec Phantom Matrix FX', {'nl': 'Effect', 'de': 'Effekt', 'en': 'Effect'}),
        ('Helix S5000 Q4 / S4000 Q4', {'nl': 'Profielspot, met filters en barndoors', 'de': 'Profilscheinwerfer mit Filtern und Torblenden', 'en': 'Profile spot, with filters and barn doors'}),
        ('Showtec Performer 3000 LED', {'nl': 'Theaterspot', 'de': 'Theaterscheinwerfer', 'en': 'Theatre spot'}),
        ('Infinity TF-300 Fresnel', {'nl': 'Fresnel, warm wit', 'de': 'Fresnel, warmweiß', 'en': 'Fresnel, warm white'}),
        ('Infinity IW-1240 / IPW-150', {'nl': 'Wash en sunpanel', 'de': 'Wash und Sunpanel', 'en': 'Wash and sun panel'}),
        ('Showtec Octostrip MKII', {'nl': 'Pixelbar', 'de': 'Pixelbar', 'en': 'Pixel bar'}),
        ('Showtec Sunstrip Active', {'nl': 'Retro-effect', 'de': 'Retro-Effekt', 'en': 'Retro effect'}),
        ('Stage Blinder FLEX Blaze', {'nl': 'Blinder', 'de': 'Blinder', 'en': 'Blinder'}),
        ('Eurolite IP PIX Strobe / Spectra Strobe', {'nl': 'Strobe', 'de': 'Strobe', 'en': 'Strobe'}),
        ('FOS Phantom Bar IP65', {'nl': 'Bar voor buiten', 'de': 'Bar für außen', 'en': 'Outdoor bar'}),
        ('Laserworld DS-3000', {'nl': 'Laser', 'de': 'Laser', 'en': 'Laser'})]),
    ('video', 'sc-06.jpg', {'nl': 'Video', 'de': 'Video', 'en': 'Video'}, [
        ('DMT Pixelmesh E12.5', {'nl': 'LED-panelen voor wanden en schermen', 'de': 'LED-Panels für Wände und Screens', 'en': 'LED panels for walls and screens'})]),
    ('effecten', 'sc-30.jpg', {'nl': 'Effecten', 'de': 'Effekte', 'en': 'Effects'}, [
        ('Antari F-4 Fazer', {'nl': 'Hazer', 'de': 'Hazer', 'en': 'Hazer'}),
        ('MagicFX Stage Flame', {'nl': 'Vlameffect', 'de': 'Flammeneffekt', 'en': 'Flame effect'}),
        ('Showgear SF-250', {'nl': 'Ventilator', 'de': 'Ventilator', 'en': 'Fan'})]),
    ('rigging', 'sc-32.jpg', {'nl': 'Truss en rigging', 'de': 'Traversen und Rigging', 'en': 'Truss and rigging'}, [
        ('Milos truss', {'nl': '0,5 tot 5 meter', 'de': '0,5 bis 5 Meter', 'en': '0.5 to 5 metres'}),
        ('Single tube', {'nl': '2 meter', 'de': '2 Meter', 'en': '2 metres'}),
        ('Showtec Wind-Up Lightstand', {'nl': 'Lichtstatief, 4 meter', 'de': 'Lichtstativ, 4 Meter', 'en': 'Lighting stand, 4 metres'}),
        ('Dynacord FG600', {'nl': 'Vliegframe', 'de': 'Flugrahmen', 'en': 'Fly frame'})]),
    ('infra', 'rack.jpg', {'nl': 'Data en infra', 'de': 'Daten und Infra', 'en': 'Data and infra'}, [
        ({'nl': 'Glasvezel', 'de': 'Glasfaser', 'en': 'Fibre'}, {'nl': 'Op haspel', 'de': 'Auf Trommel', 'en': 'On drum'}),
        ('CAT6', {'nl': 'Op haspel', 'de': 'Auf Trommel', 'en': 'On drum'}),
        ('Art-Net nodes', {'nl': '8 universes', 'de': '8 Universen', 'en': '8 universes'}),
        ('Pixelcontrollers', {'nl': 'Voor LED en pixelbars', 'de': 'Für LED und Pixelbars', 'en': 'For LED and pixel bars'})]),
]

CAT_UI = {
    'nl': {'items': 'items', 'op': '✓ Op de lijst', 'voeg': 'Op de lijst', 'een': 'item op uw aanvraaglijst', 'meer': 'items op uw aanvraaglijst',
           'hoe': 'Zet items op uw aanvraaglijst en verstuur de lijst in één keer.', 'mailintro': 'Graag een prijs voor de volgende items:'},
    'de': {'items': 'Artikel', 'op': '✓ Auf der Liste', 'voeg': 'Auf die Liste', 'een': 'Artikel auf Ihrer Anfrageliste', 'meer': 'Artikel auf Ihrer Anfrageliste',
           'hoe': 'Setzen Sie Artikel auf Ihre Anfrageliste und senden Sie sie auf einmal.', 'mailintro': 'Bitte um einen Preis für folgende Artikel:'},
    'en': {'items': 'items', 'op': '✓ On the list', 'voeg': 'Add to list', 'een': 'item on your request list', 'meer': 'items on your request list',
           'hoe': 'Add items to your request list and send it in one go.', 'mailintro': 'Please send a price for the following items:'},
}

# ---------------------------------------------------------------- Nieuws
NIEUWS = [
    {'slug': {'nl': 'nieuws-nieuwe-website.html', 'de': 'aktuelles-neue-website.html', 'en': 'news-new-website.html'},
     'datum': {'nl': 'November 2026', 'de': 'November 2026', 'en': 'November 2026'}, 'iso': '2026-11-09', 'img': 'desk-led.jpg', 'gallery': [],
     'nl': ('Een nieuwe website', 'Met een verhuurcatalogus, en voortaan ook in het Duits en Engels.',
            ['We hebben een nieuwe website. Hier vindt u wat we doen: geluid, omroep, licht en video, en stroom en infra. Ook staat er een selectie uit onze eigen voorraad, die u kunt huren.',
             'De site is er nu ook in het Duits en Engels.',
             'Op deze nieuwspagina laten we voortaan zien waar we mee bezig zijn.']),
     'de': ('Eine neue Website', 'Mit Mietkatalog, und ab jetzt auch auf Deutsch und Englisch.',
            ['Wir haben eine neue Website. Hier finden Sie, was wir machen: Ton, Beschallung, Licht und Video sowie Strom und Infrastruktur. Dazu eine Auswahl aus unserem eigenen Bestand, die Sie mieten können.',
             'Die Seite gibt es jetzt auch auf Deutsch und Englisch.',
             'Hier zeigen wir künftig, woran wir arbeiten.']),
     'en': ('A new website', 'With a rental catalogue, and now in German and English too.',
            ['We have a new website. It shows what we do: sound, public address, lighting and video, and power and infrastructure. It also lists a selection of our own equipment that you can hire.',
             'The site is now available in German and English as well.',
             'From now on, this is where we show what we are working on.'])},
    {'slug': {'nl': 'nieuws-amstel-gold-race.html', 'de': 'aktuelles-amstel-gold-race.html', 'en': 'news-amstel-gold-race.html'},
     'datum': {'nl': '2026', 'de': '2026', 'en': '2026'}, 'iso': '2026-04-01', 'img': 'amstel-hoorn-zw.jpg', 'gallery': [],
     'nl': ('Weer langs de Amstel Gold Race', 'Ook in 2026 hingen onze hoorns langs het parcours.',
            ['Langs het parcours van de Amstel Gold Race verzorgen wij de omroep. Zo hoort het publiek langs de weg wat er in de koers gebeurt.',
             'U herkent onze hoorns aan de opdruk FRANZEN BOCHOLTZ.']),
     'de': ('Wieder beim Amstel Gold Race', 'Auch 2026 hingen unsere Hörner entlang der Strecke.',
            ['Entlang der Strecke des Amstel Gold Race sorgen wir für die Beschallung. So hört das Publikum am Straßenrand, was im Rennen passiert.',
             'Sie erkennen unsere Hörner an der Aufschrift FRANZEN BOCHOLTZ.']),
     'en': ('Back along the Amstel Gold Race', 'Our horns lined the course again in 2026.',
            ['We provide the public address along the Amstel Gold Race course, so the crowd at the roadside hears what is happening in the race.',
             'You will recognise our horns by the FRANZEN BOCHOLTZ lettering.'])},
    {'slug': {'nl': 'nieuws-sportclub-25.html', 'de': 'aktuelles-sportclub-25.html', 'en': 'news-sportclub-25.html'},
     'datum': {'nl': '2025', 'de': '2025', 'en': '2025'}, 'iso': '2025-06-01', 'img': 'sc-13.jpg', 'gallery': ['sc-18.jpg', 'sc-14.jpg', 'sc-15.jpg', 'sc-19.jpg', 'sc-29.jpg'], 'credit': True,
     'nl': ('100 jaar Sportclub’25', 'Het jubileumfeest in Bocholtz, met de live productie door ons.',
            ['Sportclub’25 uit Bocholtz bestond 100 jaar, en dat werd gevierd. Wij verzorgden de live productie.',
             'Truss, moving heads, LED en een volle zaal: zo ziet een thuiswedstrijd er voor ons het liefst uit.']),
     'de': ('100 Jahre Sportclub’25', 'Das Jubiläumsfest in Bocholtz, mit der Live-Produktion von uns.',
            ['Sportclub’25 aus Bocholtz wurde 100 Jahre alt, und das wurde gefeiert. Wir haben die Live-Produktion übernommen.',
             'Traversen, Moving Heads, LED und ein voller Saal: So sieht ein Heimspiel für uns am liebsten aus.']),
     'en': ('Sportclub’25 turns 100', 'The anniversary party in Bocholtz, with live production by us.',
            ['Sportclub’25 from Bocholtz turned 100, and that called for a party. We took care of the live production.',
             'Truss, moving heads, LED and a packed hall: our favourite kind of home game.'])},
]

# ---------------------------------------------------------------- Pagina-specifieke teksten
# Schrijf gewoon en concreet. Geen slogans, geen beweringen die we niet kunnen waarmaken.
TXT = {
    'nl': {
        'home_seo': ('GTF Franzen | Geluid, omroep, licht en stroom voor evenementen', 'GTF Franzen uit Bocholtz verzorgt geluid, 100V-omroep, licht, video en stroom voor evenementen in Nederland, België en Duitsland. Eigen materiaal, eigen ploeg, sinds de jaren zestig.'),
        'h1': 'Geluid, licht en stroom voor uw evenement',
        'hero_p': 'Familiebedrijf uit Bocholtz. Sinds de jaren zestig bouwen wij evenementen op met eigen materiaal en eigen mensen, van zaalfeest tot festivalterrein.',
        'hero_alt': 'Podium met rode lichtbundels boven een vol publiek',
        'intro_kop': 'U spreekt met de mensen die het ook komen bouwen',
        'intro': ['GTF Franzen verzorgt geluid, omroep, licht, video en stroom voor evenementen in Nederland, België en Duitsland. Bijna al het materiaal is van onszelf, en we onderhouden het zelf.',
                  'Met wie u de plannen doorneemt, staat op de dag zelf ook op het terrein. Dat scheelt uitleg, en u weet bij wie u moet zijn.'],
        'feiten': [('±1960', 'begonnen in Bocholtz'), ('300+', 'eigen omroephoorns'), ('100+', 'evenementen per jaar'), ('3', 'landen: Nederland, België en Duitsland')],
        'dienst_kop': 'Wat wij doen',
        'werk_kop': 'Hier stonden wij', 'werk_p': 'Een greep uit de afgelopen jaren.',
        'werk_cap': 'Het Oud Limburgs Schuttersfeest van 2024, met meer dan 140 van onze hoorns op het terrein.',
        'roots_label': 'Sinds de jaren zestig', 'roots_kop': 'Het begon met een bus vol hoorns',
        'roots_p': ['Rond 1960 begonnen we in Bocholtz met zelfgebouwde speakers. Niet veel later reden we met hoorns op het dak naar schuttersfeesten, wielerkoersen en optochten in heel Limburg.',
                    'Het materiaal is sindsdien flink gegroeid. De naam op de hoorns is dezelfde gebleven, en het is nog altijd een familiebedrijf.'],
        'roots_btn': 'Lees ons verhaal', 'roots_cap': 'De GTF-bus, met hoorns op het dak.',
        'mag_kop': 'Uit eigen magazijn', 'mag_p': 'Bijna alles wat we inzetten is van onszelf. U kunt het ook huren, met of zonder technicus.',
        'nieuws_kop': 'Nieuws',
        # verhuur
        'verhuur_seo': ('Verhuur geluid, licht, omroep en truss | Verhuurcatalogus | GTF Franzen', 'Huur geluid, licht, 100V-omroep, LED en truss uit de eigen voorraad van GTF Franzen in Bocholtz. Met of zonder technicus. Prijzen op aanvraag.'),
        'verhuur_h1': 'Verhuur', 'verhuur_sub': 'Een selectie uit ons eigen magazijn. Te huur met of zonder technicus.',
        'verhuur_intro': 'Prijzen zijn op aanvraag. Laat weten wat u nodig heeft en voor welke datum, dan krijgt u een prijs en advies over wat bij uw evenement past.',
        'verhuur_btn': 'Prijs aanvragen', 'verhuur_onderwerp': 'Verhuuraanvraag',
        # projecten
        'proj_seo': ('Projecten | GTF Franzen', 'Een selectie van evenementen waarvoor GTF Franzen geluid, omroep, licht, video en stroom verzorgde, zoals ZLF, de Amstel Gold Race en het Oud Limburgs Schuttersfeest.'),
        'proj_h1': 'Projecten', 'proj_sub': 'Een greep uit de afgelopen jaren, van omroep langs een parcours tot de techniek voor een heel festivalterrein.',
        'proj_meer': 'Ook hier waren wij',
        # nieuws
        'nieuws_seo': ('Nieuws | GTF Franzen', 'Nieuws van GTF Franzen uit Bocholtz: projecten, materiaal en wat we verder doen.'),
        'nieuws_h1': 'Nieuws', 'nieuws_sub': 'Projecten, nieuw materiaal en wat ons verder bezighoudt.',
        # over
        'over_seo': ('Over GTF Franzen | Sinds de jaren zestig uit Bocholtz', 'GTF Franzen is een familiebedrijf uit Bocholtz dat sinds de jaren zestig geluid, omroep en later licht, video en stroom voor evenementen verzorgt.'),
        'over_h1': 'Over ons', 'over_sub': 'Een familiebedrijf uit Bocholtz, sinds de jaren zestig.',
        'over_lead': 'Wat begon met zelfgebouwde speakers, is na meer dan zestig jaar een technisch bedrijf voor evenementen in drie landen.',
        'over_p': ['Rond 1960 begonnen we met de verhuur van geluid. Al snel kwam daar omroep bij. Onze hoorns met FRANZEN BOCHOLTZ erop werden een vertrouwd beeld op schuttersfeesten, wielerkoersen en optochten in Limburg.',
                   'Daarna volgden licht, video en stroom. Het materiaal werd groter, en de evenementen ook. We zijn een familiebedrijf gebleven, waar u rechtstreeks spreekt met de mensen die het werk doen.'],
        'waarden': [('Eén aanspreekpunt', 'Van de eerste vraag tot de laatste kabel heeft u met dezelfde persoon te maken. Iemand die uw evenement kent.'),
                    ('Eigen materiaal', 'Bijna alles wat we inzetten is van onszelf en wordt door ons onderhouden. Daardoor weten we wat we meenemen, en dat het werkt.'),
                    ('Zestig jaar ervaring', 'In meer dan zestig jaar hebben we veel terreinen, tenten en zalen gezien. Er is weinig wat we nog niet zijn tegengekomen.')],
        'gebied_kop': 'Werkgebied', 'gebied_p': 'Bocholtz ligt op de grens. Aken is tien minuten rijden, Maastricht en Luik zijn dichtbij. We werken in heel Nederland, België en Duitsland.',
        # contact
        'contact_seo': ('Contact | GTF Franzen', 'Neem contact op met GTF Franzen in Bocholtz voor geluid, omroep, licht, video en stroom voor uw evenement.'),
        'contact_h1': 'Contact', 'contact_sub': 'Vertel ons over uw evenement. U krijgt antwoord van de mensen die het ook komen bouwen.',
        'f': {'naam': 'Naam', 'organisatie': 'Organisatie', 'mail': 'E-mailadres', 'datum': 'Datum van het evenement', 'locatie': 'Locatie', 'bericht': 'Wat heeft u nodig?', 'stuur': 'Versturen',
              'note': 'Uw mailprogramma opent met het bericht klaar om te versturen.'},
    },
    'de': {
        'home_seo': ('GTF Franzen | Ton, Beschallung, Licht und Strom für Veranstaltungen', 'GTF Franzen aus Bocholtz (NL, bei Aachen) liefert Ton, 100-Volt-Beschallung, Licht, Video und Strom für Veranstaltungen in Deutschland, den Niederlanden und Belgien. Eigenes Material, eigenes Team, seit den sechziger Jahren.'),
        'h1': 'Ton, Licht und Strom für Ihre Veranstaltung',
        'hero_p': 'Familienunternehmen aus Bocholtz bei Aachen. Seit den sechziger Jahren bauen wir Veranstaltungen mit eigenem Material und eigenen Leuten auf, vom Saalfest bis zum Festivalgelände.',
        'hero_alt': 'Bühne mit roten Lichtstrahlen über vollem Publikum',
        'intro_kop': 'Sie sprechen mit den Leuten, die auch aufbauen',
        'intro': ['GTF Franzen liefert Ton, Beschallung, Licht, Video und Strom für Veranstaltungen in Deutschland, den Niederlanden und Belgien. Fast das gesamte Material gehört uns, und wir warten es selbst.',
                  'Wer mit Ihnen die Pläne bespricht, steht am Veranstaltungstag auch auf dem Gelände. Das spart Erklärungen, und Sie wissen, an wen Sie sich wenden.'],
        'feiten': [('±1960', 'in Bocholtz angefangen'), ('300+', 'eigene Hornlautsprecher'), ('100+', 'Veranstaltungen pro Jahr'), ('3', 'Länder: Niederlande, Belgien und Deutschland')],
        'dienst_kop': 'Was wir machen',
        'werk_kop': 'Hier waren wir im Einsatz', 'werk_p': 'Eine Auswahl der letzten Jahre.',
        'werk_cap': 'Das Oud Limburgs Schuttersfeest 2024, mit über 140 unserer Hörner auf dem Gelände.',
        'roots_label': 'Seit den sechziger Jahren', 'roots_kop': 'Angefangen hat es mit einem Bus voller Hörner',
        'roots_p': ['Um 1960 haben wir in Bocholtz mit selbstgebauten Lautsprechern angefangen. Wenig später fuhren wir mit Hörnern auf dem Dach zu Schützenfesten, Radrennen und Umzügen in ganz Limburg.',
                    'Das Material ist seitdem kräftig gewachsen. Der Name auf den Hörnern ist derselbe geblieben, und wir sind immer noch ein Familienunternehmen.'],
        'roots_btn': 'Unsere Geschichte', 'roots_cap': 'Der GTF-Bus mit Hörnern auf dem Dach.',
        'mag_kop': 'Aus dem eigenen Lager', 'mag_p': 'Fast alles, was wir einsetzen, gehört uns. Sie können es auch mieten, mit oder ohne Techniker.',
        'nieuws_kop': 'Aktuelles',
        'verhuur_seo': ('Verleih Ton, Licht, Beschallung und Traversen | Mietkatalog | GTF Franzen', 'Mieten Sie Ton, Licht, 100-Volt-Beschallung, LED und Traversen aus dem eigenen Bestand von GTF Franzen in Bocholtz bei Aachen. Mit oder ohne Techniker. Preise auf Anfrage.'),
        'verhuur_h1': 'Verleih', 'verhuur_sub': 'Eine Auswahl aus unserem eigenen Lager. Zu mieten mit oder ohne Techniker.',
        'verhuur_intro': 'Preise gibt es auf Anfrage. Schreiben Sie uns, was Sie brauchen und für welches Datum, dann bekommen Sie einen Preis und eine Empfehlung, was zu Ihrer Veranstaltung passt.',
        'verhuur_btn': 'Preis anfragen', 'verhuur_onderwerp': 'Mietanfrage',
        'proj_seo': ('Projekte | GTF Franzen', 'Eine Auswahl von Veranstaltungen, für die GTF Franzen Ton, Beschallung, Licht, Video und Strom geliefert hat, etwa ZLF, das Amstel Gold Race und das Oud Limburgs Schuttersfeest.'),
        'proj_h1': 'Projekte', 'proj_sub': 'Eine Auswahl der letzten Jahre, von der Beschallung entlang einer Rennstrecke bis zur Technik für ein ganzes Festivalgelände.',
        'proj_meer': 'Auch hier waren wir',
        'nieuws_seo': ('Aktuelles | GTF Franzen', 'Neuigkeiten von GTF Franzen aus Bocholtz: Projekte, Material und mehr.'),
        'nieuws_h1': 'Aktuelles', 'nieuws_sub': 'Projekte, neues Material und was uns sonst beschäftigt.',
        'over_seo': ('Über GTF Franzen | Seit den sechziger Jahren aus Bocholtz', 'GTF Franzen ist ein Familienunternehmen aus Bocholtz (NL), das seit den sechziger Jahren Ton, Beschallung und später Licht, Video und Strom für Veranstaltungen liefert.'),
        'over_h1': 'Über uns', 'over_sub': 'Ein Familienunternehmen aus Bocholtz, seit den sechziger Jahren.',
        'over_lead': 'Was mit selbstgebauten Lautsprechern begann, ist nach über sechzig Jahren ein Technikunternehmen für Veranstaltungen in drei Ländern.',
        'over_p': ['Um 1960 haben wir mit dem Verleih von Tontechnik angefangen. Bald kam die Beschallung dazu. Unsere Hörner mit der Aufschrift FRANZEN BOCHOLTZ wurden auf Schützenfesten, Radrennen und Umzügen in Limburg ein vertrautes Bild.',
                   'Danach folgten Licht, Video und Strom. Das Material wurde größer, und die Veranstaltungen auch. Wir sind ein Familienunternehmen geblieben, bei dem Sie direkt mit den Leuten sprechen, die die Arbeit machen.'],
        'waarden': [('Ein Ansprechpartner', 'Von der ersten Frage bis zum letzten Kabel haben Sie mit derselben Person zu tun. Jemand, der Ihre Veranstaltung kennt.'),
                    ('Eigenes Material', 'Fast alles, was wir einsetzen, gehört uns und wird von uns gewartet. So wissen wir, was wir mitbringen und dass es funktioniert.'),
                    ('Sechzig Jahre Erfahrung', 'In über sechzig Jahren haben wir viele Gelände, Zelte und Säle gesehen. Es gibt wenig, was wir noch nicht erlebt haben.')],
        'gebied_kop': 'Einsatzgebiet', 'gebied_p': 'Bocholtz liegt direkt an der Grenze, zehn Minuten von Aachen. Maastricht und Lüttich sind nah. Wir arbeiten in ganz Deutschland, den Niederlanden und Belgien.',
        'contact_seo': ('Kontakt | GTF Franzen', 'Kontaktieren Sie GTF Franzen in Bocholtz bei Aachen für Ton, Beschallung, Licht, Video und Strom für Ihre Veranstaltung.'),
        'contact_h1': 'Kontakt', 'contact_sub': 'Erzählen Sie uns von Ihrer Veranstaltung. Wir antworten gern auf Deutsch.',
        'f': {'naam': 'Name', 'organisatie': 'Organisation', 'mail': 'E-Mail-Adresse', 'datum': 'Datum der Veranstaltung', 'locatie': 'Ort', 'bericht': 'Was brauchen Sie?', 'stuur': 'Senden',
              'note': 'Ihr E-Mail-Programm öffnet sich mit der fertigen Nachricht.'},
    },
    'en': {
        'home_seo': ('GTF Franzen | Sound, public address, lighting and power for events', 'GTF Franzen from Bocholtz provides sound, 100V public address, lighting, video and power for events in the Netherlands, Belgium and Germany. Our own equipment and crew, since the sixties.'),
        'h1': 'Sound, lighting and power for your event',
        'hero_p': 'A family business from Bocholtz. Since the sixties we have been building events with our own equipment and our own people, from village halls to festival sites.',
        'hero_alt': 'Stage with red light beams above a packed crowd',
        'intro_kop': 'You talk to the people who come and build it',
        'intro': ['GTF Franzen provides sound, public address, lighting, video and power for events in the Netherlands, Belgium and Germany. Almost all of the equipment is our own, and we maintain it ourselves.',
                  'The person you go through the plans with is also on site on the day. That saves explaining, and you know who to turn to.'],
        'feiten': [('±1960', 'started in Bocholtz'), ('300+', 'horn speakers of our own'), ('100+', 'events a year'), ('3', 'countries: the Netherlands, Belgium and Germany')],
        'dienst_kop': 'What we do',
        'werk_kop': 'Where we have worked', 'werk_p': 'A selection from recent years.',
        'werk_cap': 'The Oud Limburgs Schuttersfeest in 2024, with more than 140 of our horns across the site.',
        'roots_label': 'Since the sixties', 'roots_kop': 'It started with a van full of horns',
        'roots_p': ['Around 1960 we started in Bocholtz with home-built speakers. Not long after, we were driving to shooting festivals, cycling races and parades all over Limburg with horns on the roof.',
                    'The equipment has grown a great deal since then. The name on the horns has stayed the same, and we are still a family business.'],
        'roots_btn': 'Read our story', 'roots_cap': 'The GTF van, with horns on the roof.',
        'mag_kop': 'From our own warehouse', 'mag_p': 'Almost everything we use is our own. You can hire it too, with or without a technician.',
        'nieuws_kop': 'News',
        'verhuur_seo': ('Sound, lighting, PA and truss hire | Rental catalogue | GTF Franzen', 'Hire sound, lighting, 100V public address, LED and truss from GTF Franzen’s own stock in Bocholtz, near Aachen and Maastricht. With or without a technician. Prices on request.'),
        'verhuur_h1': 'Rental', 'verhuur_sub': 'A selection from our own warehouse. For hire with or without a technician.',
        'verhuur_intro': 'Prices are on request. Tell us what you need and for which date, and you will get a price and advice on what suits your event.',
        'verhuur_btn': 'Request a price', 'verhuur_onderwerp': 'Rental enquiry',
        'proj_seo': ('Projects | GTF Franzen', 'A selection of events for which GTF Franzen provided sound, public address, lighting, video and power, such as ZLF, the Amstel Gold Race and the Oud Limburgs Schuttersfeest.'),
        'proj_h1': 'Projects', 'proj_sub': 'A selection from recent years, from public address along a race course to the technical side of an entire festival site.',
        'proj_meer': 'We were here too',
        'nieuws_seo': ('News | GTF Franzen', 'News from GTF Franzen in Bocholtz: projects, equipment and more.'),
        'nieuws_h1': 'News', 'nieuws_sub': 'Projects, new equipment and whatever else keeps us busy.',
        'over_seo': ('About GTF Franzen | From Bocholtz since the sixties', 'GTF Franzen is a family business from Bocholtz that has provided sound, public address and later lighting, video and power for events since the sixties.'),
        'over_h1': 'About us', 'over_sub': 'A family business from Bocholtz, since the sixties.',
        'over_lead': 'What started with home-built speakers is, after more than sixty years, a technical company for events in three countries.',
        'over_p': ['We started around 1960 by hiring out sound equipment. Public address soon followed. Our horns reading FRANZEN BOCHOLTZ became a familiar sight at shooting festivals, cycling races and parades across Limburg.',
                   'Lighting, video and power came next. The equipment got bigger, and so did the events. We have remained a family business, where you speak directly with the people doing the work.'],
        'waarden': [('One point of contact', 'From the first question to the last cable you deal with the same person. Someone who knows your event.'),
                    ('Our own equipment', 'Almost everything we use is our own and maintained by us. So we know what we are bringing, and that it works.'),
                    ('Sixty years of experience', 'In more than sixty years we have seen a lot of sites, tents and halls. There is little we have not come across.')],
        'gebied_kop': 'Where we work', 'gebied_p': 'Bocholtz sits right on the border. Aachen is ten minutes away, Maastricht and Liège are close. We work throughout the Netherlands, Belgium and Germany.',
        'contact_seo': ('Contact | GTF Franzen', 'Contact GTF Franzen in Bocholtz for sound, public address, lighting, video and power for your event.'),
        'contact_h1': 'Contact', 'contact_sub': 'Tell us about your event. We are happy to reply in English.',
        'f': {'naam': 'Name', 'organisatie': 'Organisation', 'mail': 'Email address', 'datum': 'Date of the event', 'locatie': 'Location', 'bericht': 'What do you need?', 'stuur': 'Send',
              'note': 'Your email app opens with the message ready to send.'},
    },
}

# ---------------------------------------------------------------- Hulpfuncties
def rel(lang):
    return '' if lang == 'nl' else '../'


def url(key, lang, frm):
    """Link van een pagina in taal `frm` naar pagina `key` in taal `lang`."""
    s = SLUG[key][lang]
    if frm == lang:
        return s
    return rel(frm) + PREFIX[lang] + s


def jpg_width(path):
    """Breedte van een JPEG uit de header (zonder extra bibliotheken)."""
    data = path.read_bytes()
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(data[i + 7:i + 9], 'big')
        i += 2 + int.from_bytes(data[i + 2:i + 4], 'big')
    return 0


def img_size(path):
    """Breedte en hoogte van een JPEG of PNG uit de header, voor width/height op <img>
    (voorkomt verspringen tijdens het laden). (0, 0) als het niet lukt."""
    data = path.read_bytes()
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return int.from_bytes(data[16:20], 'big'), int.from_bytes(data[20:24], 'big')
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            return int.from_bytes(data[i + 7:i + 9], 'big'), int.from_bytes(data[i + 5:i + 7], 'big')
        i += 2 + int.from_bytes(data[i + 2:i + 4], 'big')
    return 0, 0


def img(name, lang, alt='', cls='', eager=False, sizes='100vw'):
    c = f' class="{cls}"' if cls else ''
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    # Kleinere versie (1200 px breed) in assets/foto/1200/ voor telefoons, als die er is
    small = ROOT / 'assets' / 'foto' / '1200' / name
    srcset = ''
    if small.exists():
        w = jpg_width(ROOT / 'assets' / 'foto' / name)
        if w > 1200:
            srcset = f' srcset="{rel(lang)}assets/foto/1200/{name} 1200w, {rel(lang)}assets/foto/{name} {w}w" sizes="{sizes}"'
    w, h = img_size(ROOT / 'assets' / 'foto' / name)
    dims = f' width="{w}" height="{h}"' if w and h else ''
    return f'<img src="{rel(lang)}assets/foto/{name}"{srcset} alt="{alt}"{dims}{c}{load} decoding="async">'


def org(lang):
    o = {
        '@context': 'https://schema.org', '@type': 'LocalBusiness', '@id': BASE + '#gtf',
        'name': 'GTF Franzen', 'alternateName': 'Franzen Bocholtz', 'url': BASE, 'logo': BASE + 'assets/foto/logo.png',
        'image': BASE + 'assets/foto/og.jpg', 'slogan': 'Sound - Light - Vision',
        'description': TXT[lang]['home_seo'][1],
        'areaServed': [{'@type': 'Country', 'name': n} for n in ('Nederland', 'België', 'Deutschland')],
        'address': {'@type': 'PostalAddress', 'streetAddress': STRAAT, 'postalCode': POSTCODE,
                    'addressLocality': PLAATS, 'addressRegion': 'Limburg', 'addressCountry': 'NL'},
        'knowsAbout': ['Geluidstechniek', 'Lichttechniek', '100V-omroep', 'Omroepinstallaties', 'ELA-Anlagen', 'Public address systems',
                       'LED-wanden', 'Stroomverdeling', 'Eventtechniek'],
        'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': DIENST[k][lang]['titel'],
                                                          '@id': BASE + PREFIX[lang] + SLUG[k][lang] + '#dienst'}} for k in DIENSTEN],
    }
    if MAIL:
        o['email'] = MAIL
    if TEL:
        o['telephone'] = TEL
    return o


def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + u} for i, (n, u) in enumerate(items)]}


def faq_ld(faq):
    return {'@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}


def strip_tags(s):
    return s.replace('<br>', ' ').replace('<em>', '').replace('</em>', '').replace('&amp;', '&')


# ---------------------------------------------------------------- Kop en voet
def head(lang, key, title, desc, alts, image='og.jpg', ld=None):
    path = PREFIX[lang] + (alts[lang] if alts else '')
    canon = BASE + (path if not path.endswith('index.html') else path[:-10])
    links = ''
    if alts:
        for l in LANGS:
            p = PREFIX[l] + alts[l]
            links += f'\n<link rel="alternate" hreflang="{l}" href="{BASE}{p[:-10] if p.endswith("index.html") else p}">'
        p = alts['nl']
        links += f'\n<link rel="alternate" hreflang="x-default" href="{BASE}{p[:-10] if p.endswith("index.html") else p}">'
    lds = ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    r = rel(lang)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canon}">{links}
<meta name="theme-color" content="#131210">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GTF Franzen">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}assets/foto/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="{r}assets/foto/icon-48.png">
<link rel="apple-touch-icon" href="{r}assets/foto/icon-180.png">
<link rel="preload" href="{r}assets/fonts/sofia-sans-condensed-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/sofia-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css?v={ver('assets/css/site.css')}">{lds}
</head>
<body>
'''


def header(lang, key, alts):
    u = UI[lang]
    nav = ''.join(f'<a href="{url(k, lang, lang)}"{" aria-current=\"page\"" if k == key else ""}>{u["nav"][k]}</a>'
                  for k in ('geluid', 'omroep', 'licht', 'stroom', 'verhuur', 'projecten', 'nieuws', 'over'))
    langs = ''
    for l in LANGS:
        if l == lang:
            langs += f'<b>{l.upper()}</b>'
        elif alts:
            langs += f'<a href="{rel(lang) + PREFIX[l] + alts[l]}" hreflang="{l}" lang="{l}" title="{TAAL[l]}">{l.upper()}</a>'
    return f'''<a class="skip" href="#main">{u["skip"]}</a>
<header class="top">
  <div class="wrap">
    <a class="logo" href="{url('home', lang, lang)}"><img src="{rel(lang)}assets/foto/logo.png" alt="GTF Franzen · Franzen Bocholtz · Sound - Light - Vision" width="1600" height="457"></a>
    <nav id="nav" aria-label="{u["menu"]}">{nav}<a class="mob-only" href="{url('contact', lang, lang)}">{u["contact"]}</a><span class="lang mob-only">{langs}</span></nav>
    <div class="r"><span class="lang">{langs}</span><a class="btn" href="{url('contact', lang, lang)}">{u["contact"]}</a>
    <button class="burger" aria-label="{u["menu"]}" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button></div>
  </div>
</header>
<main id="main">
'''


def cta(lang, subject=None):
    u = UI[lang]
    sub = quote(subject or u['onderwerp'])
    tel = f'<a class="tel" href="tel:{TEL}">{TEL_TXT or TEL}</a>' if TEL else ''
    return f'''<section class="cta" id="contact">
  <div class="wrap">
    <h2>{u["cta_kop"]}</h2>
    <div><p>{u["cta_txt"]}</p><a class="mail" href="mailto:{MAIL}?subject={sub}">{MAIL}</a>{tel}</div>
  </div>
</section>'''


def socials():
    return ''.join(f'<a href="{h}" rel="noopener">{n}</a>' for n, h in (('Instagram', INSTA), ('Facebook', FACEBOOK)) if h)


def footer(lang, alts):
    u = UI[lang]
    d = ''.join(f'<a href="{url(k, lang, lang)}">{u["nav"][k]}</a>' for k in DIENSTEN)
    m = ''.join(f'<a href="{url(k, lang, lang)}">{u["nav"][k]}</a>' for k in ('verhuur', 'projecten', 'nieuws', 'over')) + f'<a href="{url("contact", lang, lang)}">{u["contact"]}</a>'
    t = ''.join(f'<a href="{rel(lang) + PREFIX[l] + (alts[l] if alts else "index.html")}" hreflang="{l}" lang="{l}">{TAAL[l]}</a>' for l in LANGS)
    tel = f'<a href="tel:{TEL}">{TEL_TXT or TEL}</a>' if TEL else ''
    return f'''</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div><img src="{rel(lang)}assets/foto/logo.png" alt="GTF Franzen" width="1600" height="457" loading="lazy"><p style="margin:0;max-width:22em">{u["foot"]}</p></div>
      <div><h2>{u["diensten"]}</h2>{d}</div>
      <div><h2>{u["meer"]}</h2>{m}</div>
      <div><h2>{u["adres"]}</h2><address>GTF Franzen<br>{STRAAT}<br>{POSTCODE} {PLAATS}</address><a href="mailto:{MAIL}">{MAIL}</a>{tel}{socials()}
        <div class="talen">{t}</div></div>
    </div>
    <div class="end"><span>&copy; <span data-year>2026</span> GTF Franzen · Sound - Light - Vision</span><a href="{rel(lang)}privacy.html" hreflang="nl">{u["privacy"]}</a></div>
  </div>
</footer>
<script src="{rel(lang)}assets/js/site.js?v={ver('assets/js/site.js')}" defer></script>
</body>
</html>
'''


BUILT = []      # (pad, alternates)


def write(lang, key, alts, title, desc, body, image='og.jpg', ld=None):
    path = PREFIX[lang] + alts[lang]
    html = head(lang, key, title, desc, alts, image, ld) + header(lang, key, alts) + body + '\n' + footer(lang, alts)
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    BUILT.append((path, alts))
    return path


def phead(lang, crumb, h1, sub='', btns='', imgname=None, alt='', zw=False, credit=False):
    """Kop van een vervolgpagina: kruimelpad, titel en korte tekst op papier, met de foto eronder."""
    foto = f'''
<div class="pimg{' zw' if zw else ''}">{img(imgname, lang, alt, eager=True)}</div>''' if imgname else ''
    cr = f'<div class="wrap"><p class="credit">{UI[lang]["credit"]}</p></div>' if credit and imgname else ''
    return f'''<section class="phead">
  <div class="wrap">
    <p class="crumb"><a href="{url('home', lang, lang)}">GTF Franzen</a> / {crumb}</p>
    <h1>{h1}</h1>
    {f'<p class="sub">{sub}</p>' if sub else ''}
    {f'<div class="btns">{btns}</div>' if btns else ''}
  </div>
</section>{foto}{cr}'''


def loc(v, lang):
    return v[lang] if isinstance(v, dict) else v


def jaar(p):
    return p['jaar'].replace(' — ', '–') if p['jaar'] != '—' else ''


def project_rows(lang, projecten):
    rows = ''.join(f'<li><h3>{loc(p["naam"], lang)}</h3><span class="jr">{jaar(p)}</span><p>{p[lang]}</p></li>' for p in projecten)
    return f'<ul class="rows">{rows}</ul>'


def news_cards(lang, n=3):
    out = ''
    for a in NIEUWS[:n]:
        t, k, _ = a[lang]
        out += f'''<a href="{a["slug"][lang]}">{img(a["img"], lang, '', sizes='(max-width:760px) 100vw, 400px')}<span class="dt">{a["datum"][lang]}</span><h3>{t}</h3><p>{k}</p></a>'''
    return f'<div class="news">{out}</div>'


# Alt-teksten van foto's die op meer plekken staan, per taal
ALT = {
    'bus': {'nl': 'De oude GTF-bus met hoorns op het dak', 'de': 'Der alte GTF-Bus mit Hörnern auf dem Dach', 'en': 'The old GTF van with horns on the roof'},
    'ols': {'nl': 'Luchtfoto van het terrein van het Oud Limburgs Schuttersfeest', 'de': 'Luftbild des Geländes des Oud Limburgs Schuttersfeest', 'en': 'Aerial view of the Oud Limburgs Schuttersfeest site'},
    'hoorn': {'nl': 'Omroephoorn met de opdruk FRANZEN BOCHOLTZ naast een vlag van de Amstel Gold Race', 'de': 'Hornlautsprecher mit der Aufschrift FRANZEN BOCHOLTZ neben einer Fahne des Amstel Gold Race', 'en': 'Horn speaker reading FRANZEN BOCHOLTZ next to an Amstel Gold Race flag'},
    'sportclub': {'nl': 'Podium van Sportclub’25 met lichtbundels boven het publiek', 'de': 'Bühne von Sportclub’25 mit Lichtstrahlen über dem Publikum', 'en': 'The Sportclub’25 stage with light beams above the crowd'},
}

# Beschrijving van foto's in nieuwsgalerijen (alleen wat er te zien is)
ALT_FOTO = {
    'sc-14.jpg': {'nl': 'Artiest op het podium onder paars licht en LED-lampen aan truss', 'de': 'Künstler auf der Bühne unter violettem Licht und LED-Scheinwerfern an Traversen', 'en': 'Performer on stage under purple light and LED fixtures on truss'},
    'sc-15.jpg': {'nl': 'Artiest op het podium in blauw en rood licht', 'de': 'Künstler auf der Bühne in blauem und rotem Licht', 'en': 'Performer on stage in blue and red light'},
    'sc-18.jpg': {'nl': 'DJ op het podium met witte lichtbundels door de rook', 'de': 'DJ auf der Bühne mit weißen Lichtstrahlen im Nebel', 'en': 'DJ on stage with white light beams through haze'},
    'sc-19.jpg': {'nl': 'Truss en een moving head in blauw licht', 'de': 'Traversen und ein Moving Head in blauem Licht', 'en': 'Truss and a moving head in blue light'},
    'sc-29.jpg': {'nl': 'Stroboscopen en spots aan truss in oranje licht', 'de': 'Stroboskope und Scheinwerfer an Traversen in orangem Licht', 'en': 'Strobes and spots on truss in orange light'},
}

# Foto per project op de projectenpagina (archieffoto's in zwart-wit). Projecten zonder foto komen in de lijst eronder.
PROJECT_FOTO = {'Amstel Gold Race': ('amstel-zw.jpg', 'hoorn'), 'Oud Limburgs Schuttersfeest': ('ols-zw.jpg', 'ols'), 'Sportclub’25': ('sc-beams.jpg', 'sportclub')}


def project_foto(p):
    naam = p['naam']['nl'] if isinstance(p['naam'], dict) else p['naam']
    for k, v in PROJECT_FOTO.items():
        if naam.startswith(k):
            return v
    return None


# ---------------------------------------------------------------- Home
def home(lang):
    u, t = UI[lang], TXT[lang]
    feiten = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in t['feiten'])
    svc = ''
    for k in DIENSTEN:
        d, dl = DIENST[k], DIENST[k][lang]
        svc += f'''<a href="{url(k, lang, lang)}">{img(d["home"], lang, '', sizes='(max-width:700px) 100vw, 620px')}<h3>{dl["titel"]}</h3><p>{dl["kort"]}</p><span class="more">{u["lees"]} {dl["titel"][0].lower() + dl["titel"][1:] if lang != 'de' else dl["titel"]}</span></a>'''
    stock = ''.join(f'<li><b>{q}</b><span>{loc(n, lang)}</span><small>{loc(c, lang)}</small></li>' for q, n, c in UITGELICHT)
    body = f'''<section class="hero">
  {img('sc-rood.jpg', lang, t["hero_alt"], eager=True)}
  <div class="t"><div class="wrap">
    <h1>{t["h1"]}</h1>
    <p>{t["hero_p"]}</p>
    <div class="btns"><a class="btn" href="{url('contact', lang, lang)}">{u["cta"]}</a><a class="btn line" href="{url('projecten', lang, lang)}">{u["werk"]}</a></div>
  </div></div>
  <p class="credit">{u["credit"]}</p>
</section>

<section class="sec">
  <div class="wrap">
    <div class="two">
      <h2>{t["intro_kop"]}</h2>
      <div class="txt"><p class="lead">{t["intro"][0]}</p><p>{t["intro"][1]}</p></div>
    </div>
  </div>
  <div class="wrap" style="margin-top:clamp(34px,4.5vw,64px)"><div class="facts">{feiten}</div></div>
</section>

<section class="sec tone" id="diensten">
  <div class="wrap">
    <div class="sechd"><h2>{t["dienst_kop"]}</h2><a class="more" href="{url('verhuur', lang, lang)}">{u["naar_verhuur"]}</a></div>
    <div class="svc">{svc}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sechd"><div><h2>{t["werk_kop"]}</h2><p>{t["werk_p"]}</p></div><a class="more" href="{url('projecten', lang, lang)}">{u["alle_proj"]}</a></div>
    <div class="work">
      <figure>{img('ols-zw.jpg', lang, ALT['ols'][lang], sizes='(max-width:860px) 100vw, 520px')}<figcaption>{t["werk_cap"]}</figcaption></figure>
      {project_rows(lang, PROJECTEN)}
    </div>
  </div>
</section>

<section class="sec night">
  <div class="wrap">
    <div class="two even" style="align-items:center">
      <figure style="margin:0">{img('bus-zw.jpg', lang, ALT['bus'][lang])}<figcaption>{t["roots_cap"]}</figcaption></figure>
      <div class="txt"><span class="kicker">{t["roots_label"]}</span><h2>{t["roots_kop"]}</h2>
        <p style="margin-top:20px">{t["roots_p"][0]}</p><p>{t["roots_p"][1]}</p>
        <div class="btns" style="margin-top:26px"><a class="btn line" href="{url('over', lang, lang)}">{t["roots_btn"]}</a></div></div>
    </div>
    <div class="sechd" style="margin-top:clamp(56px,7vw,100px)"><div><h2>{t["mag_kop"]}</h2><p class="mut">{t["mag_p"]}</p></div><a class="btn" href="{url('verhuur', lang, lang)}">{u["naar_verhuur"]}</a></div>
    <ul class="stock">{stock}</ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sechd"><h2>{t["nieuws_kop"]}</h2><a class="more" href="{url('nieuws', lang, lang)}">{u["alle_nieuws"]}</a></div>
    {news_cards(lang)}
  </div>
</section>

{cta(lang)}'''
    alts = SLUG['home']
    ld = [org(lang), {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'GTF Franzen', 'url': BASE + PREFIX[lang], 'inLanguage': lang}]
    return write(lang, 'home', alts, t['home_seo'][0], t['home_seo'][1], body, ld=ld)


# ---------------------------------------------------------------- Dienstpagina
def dienst(lang, k):
    u, d, dl = UI[lang], DIENST[k], DIENST[k][lang]
    gear = d.get('gear_t', {}).get(lang, d['gear'])
    merken = ', '.join(g if '&amp;' in g else g.replace('&', '&amp;') for g in gear)
    gear_p = f'<p class="gear"><b>{u["materiaal"]}:</b> {merken}</p>' if k in ('geluid', 'licht') else ''
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in dl.get('faq', []))
    faq_sec = f'''<section class="sec tone">
  <div class="wrap"><div class="two">
    <h2>{u["faq"]}</h2>
    <div class="faq">{faq}</div>
  </div></div>
</section>''' if faq else ''
    mx = MATRIX_TXT[lang]
    matrix = f'''<section class="sec tight night">
  <div class="wrap"><div class="two" style="align-items:center">
    <h2 style="font-size:clamp(30px,3.2vw,44px)">{mx[0]}</h2>
    <div class="txt"><p>{mx[1]}</p><a class="btn line" href="{MATRIX}" rel="noopener">{mx[2]}</a></div>
  </div></div>
</section>''' if d.get('matrix') else ''
    andere = ''.join(f'<a href="{url(o, lang, lang)}">{u["nav"][o]}</a>' for o in DIENSTEN if o != k)
    credit = f'<div class="wrap"><p class="credit">{u["credit"]}</p></div>' if d.get('credit') else ''
    zw = d['hero'].endswith('-zw.jpg')
    body = f'''{phead(lang, dl["titel"], dl["titel"], dl["sub"],
                f'<a class="btn" href="{url("contact", lang, lang)}">{u["cta"]}</a><a class="btn line" href="{url("verhuur", lang, lang)}">{u["nav"]["verhuur"]}</a>',
                imgname=d["hero"], alt=loc(d.get("hero_alt", ""), lang), zw=zw, credit=d.get("credit"))}

<section class="sec" id="dienst">
  <div class="wrap"><div class="two" style="grid-template-columns:minmax(0,6fr) minmax(0,5fr)">
    <div class="txt"><p class="lead">{dl["lead"]}</p>{''.join(f'<p>{p}</p>' for p in dl["tekst"])}{gear_p}</div>
    <div class="box"><h2>{u["krijgt"]}</h2><ul class="checks">{''.join(f'<li>{x}</li>' for x in dl["krijg"])}</ul></div>
  </div></div>
</section>

<div class="wrap"><div class="strip{' n2' if len(d["strip"]) == 2 else ''}" aria-hidden="true">{''.join(img(f, lang, sizes='(max-width:620px) 100vw, 420px') for f in d["strip"])}</div></div>
{credit}

<section class="sec tight">
  <div class="wrap"><p class="others"><span>{u["ook"]}</span>{andere}</p></div>
</section>

{matrix}
{faq_sec}

{cta(lang, subject=dl["titel"])}'''
    alts = SLUG[k]
    ld = [org(lang)] + ([faq_ld(dl['faq'])] if dl.get('faq') else []) + [
          {'@context': 'https://schema.org', '@type': 'Service', '@id': BASE + PREFIX[lang] + alts[lang] + '#dienst', 'name': dl['titel'],
           'serviceType': dl['titel'], 'description': dl['seo'][1], 'provider': {'@id': BASE + '#gtf'},
           'areaServed': org(lang)['areaServed'], 'url': BASE + PREFIX[lang] + alts[lang], 'inLanguage': lang},
          crumbs_ld([('GTF Franzen', PREFIX[lang]), (dl['titel'], PREFIX[lang] + alts[lang])])]
    return write(lang, k, alts, dl['seo'][0], dl['seo'][1], body, image=d['hero'], ld=ld)


# ---------------------------------------------------------------- Verhuur
def verhuur(lang):
    u, t, c = UI[lang], TXT[lang], CAT_UI[lang]
    side = ''.join(f'<a href="#{cid}"><span>{loc(naam, lang)}</span><span>{len(items)}</span></a>' for cid, _, naam, items in CATALOGUS)
    cats = ''
    for cid, _, naam, items in CATALOGUS:
        rows = ''.join(f'''<li><div><b>{loc(n, lang)}</b><span>{loc(o, lang)}</span></div><button type="button" class="add" data-item="{escape(strip_tags(loc(n, lang)))}" aria-pressed="false"><span class="on">{c["op"]}</span><span class="off">+ {c["voeg"]}</span></button></li>''' for n, o in items)
        cats += f'''<section class="ccat" id="{cid}">
      <h2>{loc(naam, lang)} <small>{len(items)} {c["items"]}</small></h2>
      <ul class="crows">{rows}</ul>
    </section>'''
    body = f'''{phead(lang, t["verhuur_h1"], t["verhuur_h1"], t["verhuur_sub"])}

<section class="sec" style="padding-top:0">
  <div class="wrap"><div class="cgrid">
    <aside class="cside">
      <nav aria-label="{t["verhuur_h1"]}">{side}</nav>
      <div class="cinfo"><p>{t["verhuur_intro"]}</p><p>{c["hoe"]}</p></div>
    </aside>
    <div class="cmain">{cats}</div>
  </div></div>
</section>

<div class="cbar" data-mail="{MAIL}" data-subject="{t["verhuur_onderwerp"]}" data-intro="{escape(c["mailintro"])}">
  <span><b data-count>0</b> <span data-label-one="{c["een"]}" data-label-more="{c["meer"]}">{c["meer"]}</span></span>
  <button type="button" class="btn" data-send>{t["verhuur_btn"]}</button>
</div>

{cta(lang, subject=t["verhuur_onderwerp"])}'''
    alts = SLUG['verhuur']
    ld = [org(lang), crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['verhuur_h1'], PREFIX[lang] + alts[lang])])]
    return write(lang, 'verhuur', alts, t['verhuur_seo'][0], t['verhuur_seo'][1], body, image='faders2.jpg', ld=ld)


# ---------------------------------------------------------------- Projecten
def projecten(lang):
    u, t = UI[lang], TXT[lang]
    met = [p for p in PROJECTEN if project_foto(p)]
    zonder = [p for p in PROJECTEN if not project_foto(p)]
    cases = ''
    for p in met:
        f, a = project_foto(p)
        cases += f'<article>{img(f, lang, ALT[a][lang], sizes="(max-width:700px) 100vw, 620px")}<span class="jr">{jaar(p)}</span><h3>{loc(p["naam"], lang)}</h3><p>{p[lang]}</p></article>'
    body = f'''{phead(lang, t["proj_h1"], t["proj_h1"], t["proj_sub"])}

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="cases">{cases}</div>
    <p class="credit" style="margin:-24px 0 clamp(40px,5vw,70px)">Sportclub’25: {u["credit"]}</p>
    <h2 style="margin-bottom:24px">{t["proj_meer"]}</h2>
    {project_rows(lang, zonder)}
  </div>
</section>

{cta(lang)}'''
    alts = SLUG['projecten']
    return write(lang, 'projecten', alts, t['proj_seo'][0], t['proj_seo'][1], body, image='sc-02.jpg',
                 ld=[org(lang), crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['proj_h1'], PREFIX[lang] + alts[lang])])])


# ---------------------------------------------------------------- Nieuws
def nieuws(lang):
    t = TXT[lang]
    body = f'''{phead(lang, t["nieuws_h1"], t["nieuws_h1"], t["nieuws_sub"])}

<section class="sec" style="padding-top:0">
  <div class="wrap">{news_cards(lang, n=len(NIEUWS))}</div>
</section>

{cta(lang)}'''
    alts = SLUG['nieuws']
    return write(lang, 'nieuws', alts, t['nieuws_seo'][0], t['nieuws_seo'][1], body,
                 ld=[org(lang), crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['nieuws_h1'], PREFIX[lang] + alts[lang])])])


def artikel(lang, a):
    u, t = UI[lang], TXT[lang]
    titel, kort, alinea = a[lang]
    foto = a.get('img_art', a['img'])
    body = f'''{phead(lang, f'<a href="{url("nieuws", lang, lang)}">{t["nieuws_h1"]}</a> / {a["datum"][lang]}', titel, kort,
                imgname=foto, alt=loc(a.get("alt", ""), lang), zw=foto.endswith("-zw.jpg"), credit=a.get("credit"))}

<section class="sec">
  <div class="wrap">
    <div class="article">
      {''.join(f'<p>{p}</p>' for p in alinea)}
      <div class="btns" style="margin-top:34px"><a class="btn line" href="{url('nieuws', lang, lang)}">{u["terug"]}</a><a class="btn" href="{url('contact', lang, lang)}">{u["cta"]}</a></div>
    </div>
    {f'<div class="gallery">{"".join(img(f, lang, ALT_FOTO.get(f, {}).get(lang, ""), sizes="(max-width:700px) 50vw, 420px") for f in a["gallery"])}</div>' if a["gallery"] else ''}
  </div>
</section>

{cta(lang)}'''
    alts = a['slug']
    ld = [org(lang), {'@context': 'https://schema.org', '@type': 'NewsArticle', 'headline': titel, 'description': kort, 'datePublished': a['iso'],
                      'image': BASE + 'assets/foto/' + foto, 'inLanguage': lang, 'publisher': {'@id': BASE + '#gtf'},
                      'mainEntityOfPage': BASE + PREFIX[lang] + alts[lang]},
          crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['nieuws_h1'], PREFIX[lang] + SLUG['nieuws'][lang]), (titel, PREFIX[lang] + alts[lang])])]
    return write(lang, 'nieuws', alts, f'{titel} | GTF Franzen', kort, body, image=foto, ld=ld)


# ---------------------------------------------------------------- Over ons
def over(lang):
    u, t = UI[lang], TXT[lang]
    waarden = ''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in t['waarden'])
    feiten = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in t['feiten'])
    body = f'''{phead(lang, t["over_h1"], t["over_h1"], t["over_sub"])}

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="two even" style="align-items:center">
      <figure style="margin:0">{img('bus-zw.jpg', lang, ALT['bus'][lang], eager=True)}<figcaption>{t["roots_cap"]}</figcaption></figure>
      <div class="txt"><p class="lead">{t["over_lead"]}</p>{''.join(f'<p>{p}</p>' for p in t["over_p"])}</div>
    </div>
    <div class="facts" style="margin-top:clamp(34px,4.5vw,64px);border-top:1px solid var(--line)">{feiten}</div>
  </div>
</section>

<section class="sec tone">
  <div class="wrap"><div class="vals">{waarden}</div></div>
</section>

<section class="sec">
  <div class="wrap"><div class="two even" style="align-items:center">
    <div class="txt"><h2>{t["gebied_kop"]}</h2><p class="lead" style="margin-top:18px">{t["gebied_p"]}</p></div>
    <figure style="margin:0">{img('hoorns-zw.jpg', lang, ALT['hoorn'][lang].split(' naast ')[0].split(' neben ')[0].split(' next to ')[0], sizes='(max-width:860px) 100vw, 600px')}</figure>
  </div></div>
</section>

{cta(lang)}'''
    alts = SLUG['over']
    return write(lang, 'over', alts, t['over_seo'][0], t['over_seo'][1], body, image='bus.jpg',
                 ld=[org(lang), crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['over_h1'], PREFIX[lang] + alts[lang])])])


# ---------------------------------------------------------------- Contact
def contact(lang):
    u, t = UI[lang], TXT[lang]
    f = t['f']
    tel = f'<li><span>{u["tel"]}</span><a class="groot" href="tel:{TEL}">{TEL_TXT or TEL}</a></li>' if TEL else ''
    soc = f'<li><span>Social</span>{socials()}</li>' if socials() else ''
    body = f'''{phead(lang, t["contact_h1"], t["contact_h1"], t["contact_sub"])}

<section class="sec" style="padding-top:0">
  <div class="wrap"><div class="two" style="grid-template-columns:minmax(0,6fr) minmax(0,4fr)">
    <form class="f" data-mail="{MAIL}" data-subject="{u["onderwerp"]}">
      <label>{f["naam"]}<input name="naam" autocomplete="name" required></label>
      <label>{f["organisatie"]}<input name="organisatie" autocomplete="organization"></label>
      <label>{f["datum"]}<input name="datum"></label>
      <label>{f["locatie"]}<input name="locatie"></label>
      <label class="full">{f["bericht"]}<textarea name="bericht" required></textarea></label>
      <div class="full"><button class="btn" type="submit">{f["stuur"]}</button></div>
      <p class="note full">{f["note"]}</p>
    </form>
    <ul class="info">
      <li><span>{u["mail"]}</span><a class="groot" href="mailto:{MAIL}">{MAIL}</a></li>
      {tel}
      <li><span>{u["adres"]}</span>GTF Franzen<br>{STRAAT}<br>{POSTCODE} {PLAATS}</li>
      <li><span>{t["gebied_kop"]}</span>{u["werkgebied"]}</li>
      {soc}
    </ul>
  </div></div>
</section>'''
    alts = SLUG['contact']
    return write(lang, 'contact', alts, t['contact_seo'][0], t['contact_seo'][1], body,
                 ld=[org(lang), crumbs_ld([('GTF Franzen', PREFIX[lang]), (t['contact_h1'], PREFIX[lang] + alts[lang])])])


# ---------------------------------------------------------------- Privacy en 404 (alleen NL)
def privacy():
    body = f'''<section class="phead">
  <div class="wrap">
    <p class="crumb"><a href="index.html">GTF Franzen</a> / Privacy</p>
    <h1>Privacyverklaring</h1>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap"><div class="article">
    <p>GTF Franzen gaat zorgvuldig om met uw gegevens. Als u contact opneemt of een offerte aanvraagt, gebruiken we uw naam, contactgegevens en de informatie over uw evenement alleen om uw aanvraag te beantwoorden en uw evenement voor te bereiden.</p>
    <p>We delen uw gegevens niet met derden, behalve als dat nodig is voor de uitvoering van uw evenement en altijd in overleg. We bewaren gegevens niet langer dan nodig.</p>
    <p>Deze website gebruikt geen tracking-cookies en laadt geen lettertypen of scripts van andere partijen. De aanvraaglijst bij verhuur wordt alleen in uw eigen browser bewaard.</p>
    <p>Wilt u weten welke gegevens we van u hebben, of wilt u ze laten verwijderen? Neem dan <a href="contact.html">contact</a> met ons op.</p>
  </div></div>
</section>'''
    html = head('nl', 'privacy', 'Privacy | GTF Franzen', 'Privacyverklaring van GTF Franzen.', None) + header('nl', 'privacy', None) + body + footer('nl', None)
    (ROOT / 'privacy.html').write_text(html.replace('<link rel="canonical" href="' + BASE + '">', f'<link rel="canonical" href="{BASE}privacy.html">'))
    BUILT.append(('privacy.html', None))


def notfound():
    # 404 wordt vanaf elk pad geserveerd: absolute paden vanaf de map van de site
    root = '/' + BASE.split('/', 3)[3]
    body = f'''<section class="phead">
  <div class="wrap">
    <p class="crumb">404</p>
    <h1>Deze pagina bestaat niet</h1>
    <p class="sub">Seite nicht gefunden · Page not found</p>
    <div class="btns"><a class="btn" href="{root}">GTF Franzen</a><a class="btn line" href="{root}de/">Deutsch</a><a class="btn line" href="{root}en/">English</a></div>
  </div>
</section>'''
    html = head('nl', '404', 'Pagina niet gevonden | GTF Franzen', 'Deze pagina bestaat niet.', None) + header('nl', '404', None) + body + footer('nl', None)
    html = html.replace('href="assets/', f'href="{root}assets/').replace('src="assets/', f'src="{root}assets/')
    for k in SLUG:
        html = html.replace(f'href="{SLUG[k]["nl"]}"', f'href="{root}{SLUG[k]["nl"]}"')
    html = html.replace('href="privacy.html"', f'href="{root}privacy.html"').replace('href="de/', f'href="{root}de/').replace('href="en/', f'href="{root}en/')
    html = html.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"')
    html = html.replace(f'<link rel="canonical" href="{BASE}">\n', '')
    (ROOT / '404.html').write_text(html)


# ---------------------------------------------------------------- Oude adressen doorsturen
REDIRECTS = {
    'diensten.html': 'index.html#diensten', 'licht.html': 'licht-en-video.html', 'stroom-aggregaten.html': 'stroom-en-infra.html',
    'eventproductie.html': 'index.html#diensten', 'evenementen.html': 'projecten.html', 'festival.html': 'projecten.html',
    'bedrijfsevent.html': 'index.html', 'bruiloft-feest.html': 'index.html', 'dorpsfeest-carnaval.html': 'projecten.html',
    'vereniging-jubileum.html': 'projecten.html', 'schuttersfeest-omroep.html': 'omroep-100v.html', 'werkgebied.html': 'over-ons.html',
    'werkwijze.html': 'over-ons.html', 'over.html': 'over-ons.html', 'project-amstel-gold-race.html': 'projecten.html',
    'project-sportclub-jubileum.html': 'projecten.html', 'project-woeesj-stock.html': 'projecten.html',
    'de-100v-ela-anlage-mieten.html': 'de/100v-ela-anlage-mieten.html', 'en-100v-pa-system-hire.html': 'en/100v-pa-system-hire.html',
}


def redirects():
    for old, new in REDIRECTS.items():
        taal = old.split('-')[0] if old.startswith(('de-', 'en-')) else 'nl'
        (ROOT / old).write_text(f'''<!DOCTYPE html>
<html lang="{taal}"><head><meta charset="utf-8"><title>GTF Franzen</title>
<link rel="canonical" href="{BASE}{new.split('#')[0].replace('index.html', '')}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={new}">
</head><body><a href="{new}">GTF Franzen</a></body></html>
''')


# ---------------------------------------------------------------- Sitemap
def sitemap():
    def loc_(p):
        return BASE + (p[:-10] if p.endswith('index.html') else p)
    urls = ''
    for p, alts in BUILT:
        x = ''
        if alts:
            x = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{loc_(PREFIX[l] + alts[l])}"/>' for l in LANGS)
            x += f'<xhtml:link rel="alternate" hreflang="x-default" href="{loc_(alts["nl"])}"/>'
        urls += f'<url><loc>{loc_(p)}</loc>{x}</url>\n'
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                      f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{urls}</urlset>\n')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')


if __name__ == '__main__':
    for d in ('de', 'en'):
        shutil.rmtree(ROOT / d, ignore_errors=True)
    for lang in LANGS:
        home(lang)
        for k in DIENSTEN:
            dienst(lang, k)
        verhuur(lang)
        projecten(lang)
        nieuws(lang)
        for a in NIEUWS:
            artikel(lang, a)
        over(lang)
        contact(lang)
    privacy()
    notfound()
    redirects()
    sitemap()
    print(f'Gebouwd: {len(BUILT)} pagina\'s, {len(REDIRECTS)} doorverwijzingen')

