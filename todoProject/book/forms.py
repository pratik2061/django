from django import forms
from .models import Book, Review

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title','author','description','price','publishedDate', 'cover']
        widgets = {
            'publishedDate':forms.DateInput(attrs={'type':'date'}),
            'description':forms.Textarea(attrs={'rows':4, 'cols':15}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5, 'class': 'review-input'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'class': 'review-input'}),
        }