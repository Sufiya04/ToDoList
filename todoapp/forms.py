from typing import Any
from django import forms

class TodoList(forms.Form):
    task = forms.CharField(max_length=50)
    des = forms.CharField(max_length=100)

    def clean(self) -> dict[str, Any]:
        cleaned_data = super().clean()
        mytask = cleaned_data.get('task')
        descript = cleaned_data.get('des')
        
        if mytask and mytask.isupper():
            self.add_error('task', 'Use Lowercase letters')

        if descript and descript.isupper():
            self.add_error('des', 'Use Lowercase letters')

        print(cleaned_data)
        return cleaned_data
