from django import forms
import re

def indian_format(n):
    s = str(n)[::-1]
    groups = []
    groups.append(s[:3])
    s = s[3:]
    while s:
        groups.append(s[:2])
        s = s[2:]
    return ','.join(groups)[::-1]

class IndianNumberInput(forms.TextInput):
    def format_value(self, value):
        if value is None:
            return ''
        try:
            return indian_format(int(value))
        except:
            return value

    def value_from_datadict(self, data, files, name):
        raw = data.get(name)
        if raw:
            return re.sub(r'[^\d]', '', raw)
        return None