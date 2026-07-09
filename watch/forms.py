from django import forms

from .models import Work, Category, WatchRecord


class WorkForm(forms.ModelForm):

    class Meta:
        model = Work
        fields = ['title', 'category', 'status', 'rating']

    title = forms.CharField(
        label='Title',
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )

    category = forms.ModelChoiceField(
        label='Category',
        queryset=Category.objects.all(),
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    status = forms.ChoiceField(
        label='Status',
        choices=Work.STATUS_CHOICES,
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    rating = forms.TypedChoiceField(
        label='Rating',
        choices=Work.RATING_CHOICES,
        required=False,
        coerce=int,
        empty_value=None,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )


class WatchRecordForm(forms.ModelForm):

    class Meta:
        model = WatchRecord
        fields = ['watched_date']

    watched_date = forms.DateField(
        label='Watched Date',
        required=True,
        input_formats=['%Y-%m-%d'],
        widget=forms.DateInput(
            attrs={
                'class': 'form-control',
                'type': 'date',
            }
        ),
    )