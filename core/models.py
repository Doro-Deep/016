from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Attraction(models.Model):
    name = models.CharField(max_length=100, verbose_name='景点名称')
    description = models.TextField(verbose_name='景点描述')
    image = models.ImageField(upload_to='attractions/', null=True, blank=True, verbose_name='景点图片')
    address = models.CharField(max_length=200, verbose_name='景点地址')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='门票价格')
    open_time = models.CharField(max_length=50, verbose_name='开放时间')
    is_active = models.BooleanField(default=True, verbose_name='是否开放')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '景点'
        verbose_name_plural = '景点'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已通过'),
        ('rejected', '已拒绝'),
        ('cancelled', '已取消'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='预约用户')
    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE, verbose_name='预约景点')
    reservation_date = models.DateField(verbose_name='预约日期')
    visitor_count = models.IntegerField(verbose_name='游客人数')
    contact_phone = models.CharField(max_length=20, verbose_name='联系电话')
    contact_email = models.EmailField(null=True, blank=True, verbose_name='联系邮箱')
    remark = models.TextField(null=True, blank=True, verbose_name='备注')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='预约状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '预约'
        verbose_name_plural = '预约'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} - {self.attraction.name}'

    def total_price(self):
        return self.attraction.price * self.visitor_count
