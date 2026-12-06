from django import template

register = template.Library()


@register.filter
def json_ld(published_content, container=None):
    """JSON-LD (schema.org) of a published content, or of one of its containers if given."""
    return published_content.get_json_ld(container=container)
