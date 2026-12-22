from django import forms
from basic.models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'categories']
    
    # This is the place the data will go to so if you want how the data validation you give 
    # You can do it here
    # validating our data with clean__fieldname.
    
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if "spam" in title:
            raise forms.ValidationError("Titles can not have spam keyword.")
        return title
     