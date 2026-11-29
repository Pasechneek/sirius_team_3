from django.db import models


class Event(models.Model):
    """Алиас для Event из afisha - для совместимости event app."""
    
    class Meta:
        app_label = 'event'
        
    @staticmethod
    def get_object(event_id):
        from afisha.models import Event as AfishaEvent
        return AfishaEvent.objects.get(event_id=event_id)
