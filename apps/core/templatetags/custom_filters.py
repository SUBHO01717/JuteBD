from django import template

register = template.Library()


@register.filter
def replace(value, args):
    """
    Replace occurrences of a substring with another substring.
    Usage: {{ value|replace:"search:replacement" }}
    """
    if ":" not in args:
        return value
    
    search, replacement = args.split(":", 1)
    return str(value).replace(search, replacement)


@register.filter
def split(value, sep):
    """
    Split a string by a separator.
    Usage: {{ value|split:":" }}
    """
    return str(value).split(sep)
