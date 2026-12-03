# Room Reservation API

## Algemene beschrijving

Deze applicatie wordt door NOVI beschikbaar gesteld voor de integrale eindopdracht van de leerlijn DevOps. De applicatie is een REST API voor het beheren en reserveren van vergaderruimtes en maakt gebruik van een PostgreSQL-database voor persistente gegevensopslag.

Voor de integrale eindopdracht kun je gebruikmaken van deze applicatie om zelfstandig een geautomatiseerd software-deliveryproces te ontwerpen, realiseren en evalueren. Hierbij volg je de eisen en instructies zoals beschreven in de eindopdracht.

De applicatie is ontwikkeld in Python met behulp van FastAPI, SQLAlchemy en Pydantic. Voor het beheren van het databaseschema wordt gebruikgemaakt van Alembic. De applicatie is voorzien van unit- en integratietesten die met Pytest kunnen worden uitgevoerd.

## De applicatie lokaal uitvoeren

Voor het lokaal uitvoeren van de applicatie heb je Python 3.12 en PostgreSQL 16 nodig.

### 1. Afhankelijkheden installeren

Maak vanuit de projectmap een virtuele Python-omgeving aan, activeer deze en installeer de benodigde afhankelijkheden:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Wanneer je Windows PowerShell gebruikt, activeer je de virtuele omgeving met het volgende commando:

```powershell
.venv\Scripts\Activate.ps1
```

Voer daarna het installatiecommando uit.

### 2. Database inrichten

Voer de onderstaande SQL-commando's eenmalig uit met een lokaal PostgreSQL-beheerdersaccount. Zorg ervoor dat autocommit is ingeschakeld.

```sql
CREATE ROLE reservation_dev LOGIN PASSWORD 'local-dev-password';
CREATE DATABASE reservations OWNER reservation_dev;
CREATE DATABASE reservations_test OWNER reservation_dev;
```

Gebruik deze inloggegevens uitsluitend voor je lokale ontwikkelomgeving.

### 3. Applicatie starten

Voer vanuit de projectmap de initiële databasemigratie uit en start de applicatie:

```bash
alembic upgrade head
python run.py
```

De interactieve API-documentatie is beschikbaar via [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). Via deze documentatie kun je de beschikbare endpoints raadplegen en uitvoeren.

## Testen uitvoeren

De applicatie bevat zeven unittesten en zes integratietesten. De unittesten controleren de businesslogica van de applicatie. De integratietesten controleren de werking van de API en de interactie met de PostgreSQL-database.

Voer de onderstaande commando's uit vanuit de projectmap om de testen uit te voeren:

```bash
python -m pytest tests/unit
python -m pytest tests/integration
```

De integratietesten maken gebruik van de afzonderlijke lokale testdatabase `reservations_test`. De tabellen van de applicatie worden tijdens het uitvoeren van de integratietesten opnieuw aangemaakt. Sla daarom geen gegevens op in deze database die je wilt behouden.

## API-endpoints

| HTTP-methode | Endpoint | Functionaliteit |
| --- | --- | --- |
| GET | /rooms | Vergaderruimtes ophalen |
| GET | /rooms/{id} | Een specifieke vergaderruimte ophalen |
| POST | /rooms | Een vergaderruimte toevoegen |
| PATCH | /rooms/{id} | Een vergaderruimte wijzigen |
| GET | /reservations | Reserveringen ophalen |
| GET | /reservations/{id} | Een specifieke reservering ophalen |
| POST | /reservations | Een reservering aanmaken |
| DELETE | /reservations/{id} | Een reservering annuleren |

### Voorbeeld van een vergaderruimte

```json
{
  "name": "Orion",
  "capacity": 8,
  "location": "First floor"
}
```

### Voorbeeld van een reservering

Gebruik voor `room_id` het ID van een bestaande vergaderruimte.

```json
{
  "room_id": 1,
  "title": "Project meeting",
  "start_time": "2030-01-15T09:00:00Z",
  "end_time": "2030-01-15T10:00:00Z",
  "attendees": 4
}
```

Bij het aanmaken van een reservering gelden de volgende regels:

- De begin- en eindtijd zijn voorzien van een tijdzone.
- De eindtijd ligt na de begintijd.
- Het aantal deelnemers is positief en overschrijdt de capaciteit van de vergaderruimte niet.
- Reserveringen voor dezelfde vergaderruimte mogen elkaar niet overlappen.
- Alleen bestaande en actieve vergaderruimtes kunnen worden gereserveerd.

Maak bij het gebruiken en testen van de applicatie uitsluitend gebruik van fictieve gegevens.
