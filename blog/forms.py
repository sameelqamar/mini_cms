from django import forms
from .models import Post
from django.contrib.auth.forms import UserCreationForm
class RegisterForm(UserCreationForm):
 pass # the default form is enough for now

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content"]  # author and status are NOT in the form

    # clean_<field name> runs automatically for that field
    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) < 5:
            raise forms.ValidationError("Title must be at least 5 characters.")
        return title

