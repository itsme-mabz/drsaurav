with open('base/templates/base/speciality-detail.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Update meta title
content = content.replace(
    '{% block title %}{{ service.name }} - Medanta Clone{% endblock %}',
    '{% block title %}{% if service.meta_title %}{{ service.meta_title }}{% else %}{{ service.name }} - Medanta Clone{% endif %}{% endblock %}'
)

# Update meta description
old_meta = '{% block meta_description %}Get in touch with Medanta Clone - We\'re here to help{% endblock %}'
new_meta = '{% block meta_description %}{% if service.meta_description %}{{ service.meta_description }}{% else %}{{ service.name }} - Expert medical care{% endif %}{% endblock %}'
content = content.replace(old_meta, new_meta)

with open('base/templates/base/speciality-detail.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Template updated with dynamic meta tags')
