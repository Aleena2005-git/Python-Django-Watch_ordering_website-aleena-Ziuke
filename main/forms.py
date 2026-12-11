from django import forms
from .models import Category,Product

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'image']
        widgets = {

            'name': forms.TextInput(attrs={'class': 'form-control','placeholder':'Category Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control','placeholder':'Category Description','rows':4}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        
        }

        labels = {
            'name': 'Category Name',
            'description': 'Category Description',
            'image': 'Category Image',
        }


class productForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','description','price','image','gender']
        widgets = {

            'name': forms.TextInput(attrs={'class': 'form-control','placeholder':'product Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control','placeholder':'product Description','rows':4}),
            'price':forms.NumberInput(attrs={'class':'form-control','placeholder':'product Price'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'gender': forms.TextInput(attrs={'class': 'form-control','placeholder':'Gender'}),
        
        }

        labels = {
            'name': 'product Name',
            'description': 'product Description',
            'price':'product Price',
            'image': 'product Image',
            'gender': 'Gender',
        }
