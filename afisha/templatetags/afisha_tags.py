from django import template

register = template.Library()


@register.filter
def dir_class(direction):
    """Возвращает CSS-класс направления события."""
    tech_dirs = [
        "Технологии и бизнес",
        "Технологии и туризм",
        "Технологии и наука",
    ]
    sci_dirs = [
        "Наука и просвещение",
        "Наука и инновации",
        "Биомедицина и фармацевтика",
    ]
    biz_dirs = [
        "Бизнес и кооперация",
        "Предпринимательство",
    ]
    
    if direction in tech_dirs:
        return "tech"
    elif direction in sci_dirs:
        return "sci"
    elif direction in biz_dirs:
        return "biz"
    else:
        return "edu"


@register.filter
def pill_class(registration_status):
    """Возвращает CSS-класс статуса регистрации."""
    classes = {
        "Открыта": "open",
        "Скоро": "soon",
        "Закрыта": "closed",
    }
    return classes.get(registration_status, "open")
