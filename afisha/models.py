from django.db import models


class Event(models.Model):
    """Модель мероприятия, соответствующая структуре Сириус_демо_события.csv"""

    class Direction(models.TextChoices):
        TECHNOLOGY_BUSINESS = "Технологии и бизнес", "Технологии и бизнес"
        EDUCATION_AI = "Образование и ИИ", "Образование и ИИ"
        TECHNOLOGY_TOURISM = "Технологии и туризм", "Технологии и туризм"
        BUSINESS_COOPERATION = "Бизнес и кооперация", "Бизнес и кооперация"
        SCIENCE_EDUCATION = "Наука и просвещение", "Наука и просвещение"
        TECHNOLOGY_SCIENCE = "Технологии и наука", "Технологии и наука"
        ENTREPRENEURSHIP = "Предпринимательство", "Предпринимательство"
        IT_EDUCATION = "ИТ и образование", "ИТ и образование"
        SPORT_TECHNOLOGY = "Спорт и технологии", "Спорт и технологии"
        BIOMEDICINE = "Биомедицина и фармацевтика", "Биомедицина и фармацевтика"
        SCIENCE_INNOVATION = "Наука и инновации", "Наука и инновации"

    class EventType(models.TextChoices):
        FORUM = "Форум", "Форум"
        HACKATHON = "Хакатон", "Хакатон"
        BUSINESS_MEETING = "Деловая встреча", "Деловая встреча"
        LECTORY = "Лекторий", "Лекторий"
        EXHIBITION = "Выставка", "Выставка"
        INTENSIVE = "Интенсив", "Интенсив"
        CONFERENCE = "Конференция", "Конференция"
        NETWORKING = "Нетворкинг", "Нетворкинг"
        INTERNATIONAL_FORUM = "Международный форум", "Международный форум"

    class Format(models.TextChoices):
        OFFLINE = "Офлайн", "Офлайн"
        ONLINE = "Онлайн", "Онлайн"
        HYBRID = "Гибрид", "Гибрид"

    class Access(models.TextChoices):
        FOR_ALL = "Для всех", "Для всех"
        ONLY_RESIDENTS = "Только резиденты", "Только резиденты"
        BY_INVITATION = "По приглашению", "По приглашению"
        BY_SELECTION = "По отбору", "По отбору"

    class PriceType(models.TextChoices):
        FREE = "Бесплатно", "Бесплатно"
        PAID = "Платно", "Платно"

    class EventStatus(models.TextChoices):
        SCHEDULED = "Запланировано", "Запланировано"
        COMPLETED = "Завершено", "Завершено"
        CANCELLED = "Отменено", "Отменено"
        RESCHEDULED = "Перенесено", "Перенесено"

    class RegistrationStatus(models.TextChoices):
        OPEN = "Открыта", "Открыта"
        CLOSED = "Закрыта", "Закрыта"
        SOON = "Скоро", "Скоро"

    # === Основные поля ===
    event_id = models.CharField(max_length=10, primary_key=True, db_column="id")
    title = models.CharField(max_length=255, default="", verbose_name="Название")
    direction = models.CharField(
        max_length=100, default="", choices=Direction.choices, verbose_name="Направление"
    )
    event_type = models.CharField(
        max_length=50, default="", choices=EventType.choices, verbose_name="Тип события"
    )
    format = models.CharField(
        max_length=20, default="", choices=Format.choices, verbose_name="Формат"
    )

    # === Даты и время ===
    start_at_msk = models.DateTimeField(null=True, blank=True, verbose_name="Начало (МСК)")
    end_at_msk = models.DateTimeField(null=True, blank=True, verbose_name="Окончание (МСК)")

    # === Место ===
    city = models.CharField(max_length=100, default="", verbose_name="Город")
    venue = models.CharField(max_length=255, db_column="venue_demo", default="", verbose_name="Площадка")

    # === Участие ===
    audience = models.TextField(default="", verbose_name="Целевая аудитория")
    access = models.CharField(
        max_length=30, default="", choices=Access.choices, verbose_name="Доступ"
    )
    price_type = models.CharField(
        max_length=20, default="", choices=PriceType.choices, verbose_name="Тип оплаты"
    )

    # === Статусы ===
    event_status = models.CharField(
        max_length=20, default="", choices=EventStatus.choices, verbose_name="Статус события"
    )
    registration_status = models.CharField(
        max_length=20, default="", choices=RegistrationStatus.choices, verbose_name="Статус регистрации"
    )
    registration_deadline = models.DateField(
        null=True, blank=True, verbose_name="Дедлайн регистрации"
    )

    # === Описание ===
    short_description = models.TextField(
        blank=True, default="", verbose_name="Краткое описание"
    )
    description = models.TextField(
        blank=True, default="", verbose_name="Полное описание"
    )
    program = models.TextField(
        blank=True, default="", db_column="program_demo", verbose_name="Программа"
    )

    # === Ссылки ===
    source_url = models.URLField(blank=True, default="", verbose_name="Ссылка на источник")
    registration_url = models.URLField(
        blank=True, default="", verbose_name="Ссылка на регистрацию"
    )

    # === Флаги ===
    is_demo = models.BooleanField(default=False, verbose_name="Демо-данные")

    # === Изображение ===
    image = models.CharField(
        max_length=100, default="", verbose_name="Изображение",
        help_text="Имя файла из frontend/img/ (например: p5.jpg)"
    )

    class Meta:
        db_table = "afisha_event"
        verbose_name = "Мероприятие"
        verbose_name_plural = "Мероприятия"
        ordering = ["start_at_msk"]

    def __str__(self):
        return f"{self.title} ({self.start_at_msk.strftime('%d.%m.%Y') if self.start_at_msk else 'N/A'})"
