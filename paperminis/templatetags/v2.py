from django import template

register = template.Library()

# The only place the address of Monsterforge V2 is defined for templates.
V2_URL = 'https://forge-ng.dice.quest/'


@register.simple_tag
def v2_url():
    return V2_URL
