from django import forms
from .models import Citizen
from django import forms
from .models import Yojana, RationNotice, Announcement

class YojanaForm(forms.ModelForm):
    class Meta:
        model = Yojana
        fields = '__all__'


class RationNoticeForm(forms.ModelForm):
    class Meta:
        model = RationNotice
        fields = '__all__'


class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = '__all__'
class CitizenForm(forms.ModelForm):
    class Meta:
        model = Citizen
        fields = ['name', 'email', 'mobile', 'address']