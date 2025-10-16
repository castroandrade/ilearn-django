from django import template

register = template.Library()

@register.filter
def multiply(value, arg):
    try:
        # Substitui vírgula por ponto antes da conversão
        value = float(str(value).replace(',', '.'))
        arg = float(arg)
        return value * arg
    except ValueError:
        return 0