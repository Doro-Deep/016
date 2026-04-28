from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Attraction, Reservation


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='邮箱')
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': '用户名',
            'password1': '密码',
            'password2': '确认密码',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'


class AttractionForm(forms.ModelForm):
    class Meta:
        model = Attraction
        fields = ['name', 'description', 'image', 'address', 'price', 'open_time', 'is_active']
        labels = {
            'name': '景点名称',
            'description': '景点描述',
            'image': '景点图片',
            'address': '景点地址',
            'price': '门票价格',
            'open_time': '开放时间',
            'is_active': '是否开放',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'is_active':
                field.widget.attrs['class'] = 'form-control'
            else:
                field.widget.attrs['class'] = 'form-check-input'


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['reservation_date', 'visitor_count', 'contact_phone', 'contact_email', 'remark']
        labels = {
            'reservation_date': '预约日期',
            'visitor_count': '游客人数',
            'contact_phone': '联系电话',
            'contact_email': '联系邮箱',
            'remark': '备注',
        }
        widgets = {
            'reservation_date': forms.DateInput(attrs={'type': 'date'}),
            'remark': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            if field_name != 'contact_email' and field_name != 'remark':
                field.required = True
