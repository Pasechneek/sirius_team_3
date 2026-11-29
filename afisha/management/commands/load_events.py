import csv
import os
from pathlib import Path

from django.core.management.base import BaseCommand
from django.utils import timezone

from afisha.models import Event


class Command(BaseCommand):
    help = 'Загрузка событий из CSV файла Сириус_демо_события.csv'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            default=None,
            help='Путь к CSV файлу. Если не указан, ищется автоматически.',
        )

    def handle(self, *args, **options):
        csv_path = options['file'] or self._find_csv()

        if not csv_path or not os.path.exists(csv_path):
            self.stdout.write(
                self.style.ERROR('CSV файл не найден. Укажите путь через --file')
            )
            return

        self.stdout.write(f'Загрузка из: {csv_path}')

        loaded = 0
        updated = 0

        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                defaults = {
                    'title': row.get('title', ''),
                    'direction': row.get('direction', ''),
                    'event_type': row.get('event_type', ''),
                    'format': row.get('format', ''),
                    'start_at_msk': self._parse_datetime(row.get('start_at_msk')),
                    'end_at_msk': self._parse_datetime(row.get('end_at_msk')),
                    'city': row.get('city', ''),
                    'venue': row.get('venue_demo', ''),
                    'audience': row.get('audience', ''),
                    'access': row.get('access', ''),
                    'price_type': row.get('price_type', ''),
                    'event_status': row.get('event_status', ''),
                    'registration_status': row.get('registration_status', ''),
                    'registration_deadline': self._parse_date(row.get('registration_deadline')),
                    'short_description': row.get('short_description', ''),
                    'description': row.get('description', ''),
                    'program': row.get('program_demo', ''),
                    'source_url': row.get('source_url', ''),
                    'registration_url': row.get('registration_url', ''),
                    'is_demo': True,
                }

                event_id = row.get('id', '').strip()
                if not event_id:
                    continue

                obj, created = Event.objects.update_or_create(
                    event_id=event_id,
                    defaults=defaults,
                )

                if created:
                    loaded += 1
                    self.stdout.write(
                        f'  Создано: {obj.title} ({event_id})'
                    )
                else:
                    updated += 1
                    self.stdout.write(
                        self.style.WARNING(
                            f'  Обновлено: {obj.title} ({event_id})'
                        )
                    )

        self.stdout.write(
            self.style.SUCCESS(
                f'\nЗагрузка завершена: {loaded} создано, {updated} обновлено'
            )
        )

    def _find_csv(self):
        """Ищет CSV файл автоматически."""
        possible_paths = [
            Path('Дополнительные данные/Сириус_демо_события.csv'),
            Path('Дополнительные данные/Сириус_демо_события.csv'),
            Path('data/sirius_events.csv'),
        ]
        for p in possible_paths:
            if p.exists():
                return str(p.resolve())
        return None

    def _parse_datetime(self, value):
        """Парсит строку даты/времени в datetime."""
        if not value:
            return None
        try:
            return timezone.make_aware(
                timezone.datetime.strptime(value.strip(), '%Y-%m-%d %H:%M')
            )
        except (ValueError, TypeError):
            return None

    def _parse_date(self, value):
        """Парсит строку даты в date."""
        if not value:
            return None
        try:
            return timezone.datetime.strptime(value.strip(), '%Y-%m-%d').date()
        except (ValueError, TypeError):
            return None
