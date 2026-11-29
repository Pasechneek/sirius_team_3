from afisha.views import EventDetailView as AfishaEventDetailView


class EventDetailView(AfishaEventDetailView):
    """
    Переиспользует EventDetailView из afisha для event app.
    Это позволяет иметь два разных URL-паттерна для одного и того же функционала.
    """
    template_name = 'event.html'
