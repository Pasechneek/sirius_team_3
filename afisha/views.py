import json
from datetime import datetime, date

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.generic import ListView, DetailView

from afisha.models import Event


def get_direction_color(direction):
    """Возвращает цвета для направления события."""
    colors = {
        'Технологии и бизнес': ['#E5E4F6', '#8681D5', '#8681D5'],
        'Технологии и туризм': ['#E5E4F6', '#8681D5', '#8681D5'],
        'Технологии и наука': ['#E5E4F6', '#8681D5', '#8681D5'],
        'Наука и просвещение': ['#F8FCFF', '#D2EAFF', '#A6D7FF'],
        'Наука и инновации': ['#F8FCFF', '#D2EAFF', '#A6D7FF'],
        'Биомедицина и фармацевтика': ['#F8FCFF', '#D2EAFF', '#A6D7FF'],
        'Бизнес и кооперация': ['#FCFBFF', '#EDE9FF', '#EDE9FF'],
        'Предпринимательство': ['#FCFBFF', '#EDE9FF', '#EDE9FF'],
        'ИТ и образование': ['#FFF7EE', '#F8E4CB', '#FFE9D0'],
        'Образование и ИИ': ['#FFF7EE', '#F8E4CB', '#FFE9D0'],
        'Спорт и технологии': ['#FFF7EE', '#F8E4CB', '#FFE9D0'],
    }
    return colors.get(direction, ['#F0F0F0', '#CCCCCC', '#CCCCCC'])


def get_pill_color(registration_status):
    """Возвращает цвета для статуса регистрации."""
    colors = {
        'Открыта': ['#DAFDB1', '#8FEA20'],
        'Скоро': ['#D8FBF9', '#20EAE0'],
        'Закрыта': ['#FCCCC9', '#EA3B20'],
    }
    return colors.get(registration_status, ['#F0F0F0', '#CCCCCC'])


def event_to_dict(event):
    """Конвертирует модель Event в словарь для JSON."""
    direction_colors = get_direction_color(event.direction)
    pill_colors = get_pill_color(event.registration_status)

    return {
        'id': event.event_id,
        'title': event.title,
        'direction': event.direction,
        'event_type': event.get_event_type_display(),
        'format': event.get_format_display(),
        'start': event.start_at_msk.strftime('%Y-%m-%d') if event.start_at_msk else '',
        'end': event.end_at_msk.strftime('%Y-%m-%d') if event.end_at_msk else '',
        'city': event.city,
        'venue': event.venue,
        'audience': event.audience,
        'access': event.get_access_display(),
        'price_type': event.get_price_type_display(),
        'event_status': event.event_status,
        'registration_status': event.registration_status,
        'registration_deadline': event.registration_deadline.strftime('%Y-%m-%d') if event.registration_deadline else '',
        'short_description': event.short_description,
        'description': event.description,
        'program': event.program,
        'source_url': event.source_url,
        'registration_url': event.registration_url,
        'is_demo': event.is_demo,
        'direction_colors': direction_colors,
        'pill_colors': pill_colors,
    }


def parse_program(program_text):
    """Парсит текстовую программу в список событий программы."""
    if not program_text:
        return []
    
    items = [p.strip() for p in program_text.split(';') if p.strip()]
    result = []
    
    for item in items:
        # Пробуем извлечь время в формате ЧЧ:ММ – ЧЧ:ММ
        time_part = ''
        title = item
        description = ''
        
        if '–' in item:
            parts = item.split('–', 1)
            time_part = parts[0].strip()
            rest = parts[1].strip()
        elif '-' in item:
            parts = item.split('-', 1)
            time_part = parts[0].strip()
            rest = parts[1].strip()
        else:
            rest = item
        
        # Пробуем извлечь описание после закрывающей скобки
        if ']' in rest:
            bracket_parts = rest.split(']', 1)
            title = bracket_parts[0].lstrip('[').strip()
            description = bracket_parts[1].strip()
        else:
            title = rest
        
        result.append({
            'time': time_part,
            'title': title,
            'description': description,
        })
    
    return result


class AfishaIndexView(ListView):
    model = Event
    template_name = 'index.html'
    context_object_name = 'events'
    paginate_by = 20

    def get_queryset(self):
        """Возвращает запланированные события, отсортированные по дате."""
        return Event.objects.filter(
            event_status__in=['Запланировано', 'Перенесено']
        ).order_by('start_at_msk')

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(object_list=object_list, **kwargs)
        
        # Прошедшие события
        context['past_events'] = Event.objects.filter(
            event_status='Завершено'
        ).order_by('-start_at_msk')[:5]
        
        return context


class EventDetailView(DetailView):
    model = Event
    template_name = 'event.html'
    context_object_name = 'event'
    slug_field = 'event_id'
    slug_url_kwarg = 'event_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event = self.object
        
        # Парсим программу
        event.program_items = parse_program(event.program)
        
        # Связанные события (другие события того же месяца)
        if event.start_at_msk:
            year = event.start_at_msk.year
            month = event.start_at_msk.month
            related = Event.objects.filter(
                start_at_msk__year=year,
                start_at_msk__month=month,
            ).exclude(event_id=event.event_id)[:4]
            
            context['related_events_json'] = json.dumps(
                [event_to_dict(e) for e in related],
                ensure_ascii=False,
                indent=2
            )
        else:
            context['related_events_json'] = '[]'
        
        return context
