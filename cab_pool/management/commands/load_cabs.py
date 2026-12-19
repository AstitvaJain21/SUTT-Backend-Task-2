import csv

from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand

from cab_pool.models import Cab, Destination


class Command(BaseCommand):
    help = "Load cabs from a CSV file"

    def add_arguments(self, parser):
        parser.add_argument("path")

    def handle(self, *args, **options):
        with open(options["path"], newline="") as f:
            for line_no, row in enumerate(csv.DictReader(f), start=2):
                try:
                    destination = Destination.objects.get(name=row["destination"])
                except Destination.DoesNotExist:
                    self.stderr.write(f"Row {line_no}: unknown destination {row['destination']}")
                    continue

                cab = Cab(
                    number=row["number"],
                    driver_name=row["driver_name"],
                    driver_phone=row["driver_phone"],
                    destination=destination,
                    date=row["date"],
                    time_slot=row["time_slot"],
                    seats=row["seats"],
                    fare=row["fare"],
                )

                try:
                    cab.full_clean()
                except ValidationError as e:
                    self.stderr.write(f"Row {line_no}: {e}")
                    continue
                
                if Cab.objects.filter(number=cab.number, date=cab.date, time_slot=cab.time_slot).exists():
                    self.stdout.write(f"Row {line_no}: already loaded, skipped")
                    continue

                
                cab.save()
                self.stdout.write(f"Row {line_no}: added {cab.number}")