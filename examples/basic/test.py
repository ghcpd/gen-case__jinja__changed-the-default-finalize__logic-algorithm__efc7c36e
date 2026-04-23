import re

from jinja2 import Environment
from jinja2.loaders import DictLoader


def strip_html_comments(source: str, name: str) -> str:
    """Preprocessor that removes HTML comments from template source."""
    return re.sub(r"<!--.*?-->", "", source, flags=re.DOTALL)


env = Environment(
    loader=DictLoader(
        {
            "child.html": """\
{% extends default_layout or 'default.html' %}
{% import 'helpers.html' as helpers %}
{% macro get_the_answer() %}42{% endmacro %}
{% set title = 'Hello World' %}
{% block body %}
    {{ get_the_answer() }}
    {{ helpers.conspirate() }}
{% endblock %}
""",
            "default.html": """\
<!doctype html>
<!-- base layout template -->
<title>{{ title }}</title>
{% block body %}{% endblock %}
""",
            "helpers.html": """\
{% macro conspirate() %}23{% endmacro %}
""",
        },
        preprocessor=strip_html_comments,
    )
)
tmpl = env.get_template("child.html")
print(tmpl.render())

# Render again to demonstrate tracking
tmpl.render()
print(f"Template rendered {tmpl.render_count} time(s)")

# Demonstrate the compiler.none_string policy: None values render
# as empty strings by default instead of the Python repr "None".
none_tmpl = env.from_string("Value: [{{ value }}]")
print(none_tmpl.render(value=None))  # "Value: []"
print(none_tmpl.render(value=42))    # "Value: [42]"
