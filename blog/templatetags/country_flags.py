# blog/templatetags/country_flags.py
"""
from django import template

register = template.Library()

flags = {
    "IN": "🇮🇳",
    "US": "🇺🇸",
    "GB": "🇬🇧",
    "CA": "🇨🇦",
    # ... baki countries
}

@register.filter
def flag(country_code):
    return flags.get(country_code, "")
"""
from django import template

register = template.Library()

flags = {
    "IN": "🇮🇳",
    "US": "🇺🇸",
    "GB": "🇬🇧",
    "CA": "🇨🇦",
    "AU": "🇦🇺",
    "DE": "🇩🇪",
    "FR": "🇫🇷",
    "JP": "🇯🇵",
    "CN": "🇨🇳",
    # baki countries add kar do
}

@register.filter
def flag(country_code):
    return flags.get(country_code, "")