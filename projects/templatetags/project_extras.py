from django import template

register = template.Library()

@register.filter
def split(value, arg=','):
    """Splits the string by the argument."""
    if not value:
        return []
    return [item.strip() for item in value.split(arg)]

@register.filter
def remove_comma(value):
    """Removes commas from string (not really needed if we split, but for safety)"""
    return value.replace(',', '')
