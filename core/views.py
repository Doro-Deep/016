from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.utils import timezone
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Attraction, Reservation
from .forms import ReservationForm, AttractionForm, UserRegisterForm

PAGE_SIZE = 10


def home(request):
    attractions = Attraction.objects.filter(is_active=True).order_by('-created_at')
    
    paginator = Paginator(attractions, PAGE_SIZE)
    page = request.GET.get('page')
    
    try:
        attractions_page = paginator.page(page)
    except PageNotAnInteger:
        attractions_page = paginator.page(1)
    except EmptyPage:
        attractions_page = paginator.page(paginator.num_pages)
    
    return render(request, 'core/home.html', {
        'attractions': attractions_page,
        'page_obj': attractions_page,
        'is_paginated': paginator.num_pages > 1,
    })


def attraction_detail(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk)
    return render(request, 'core/attraction_detail.html', {'attraction': attraction})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, '登录成功！')
            if user.is_superuser:
                return redirect('admin_dashboard')
            return redirect('home')
        else:
            messages.error(request, '用户名或密码错误！')
    
    return render(request, 'core/login.html')


def user_register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '注册成功！请登录。')
            return redirect('login')
    else:
        form = UserRegisterForm()
    
    return render(request, 'core/register.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request, '已退出登录！')
    return redirect('home')


@login_required
def make_reservation(request, attraction_id):
    attraction = get_object_or_404(Attraction, pk=attraction_id)
    
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.attraction = attraction
            reservation.save()
            messages.success(request, '预约成功！等待管理员审核。')
            return redirect('my_reservations')
    else:
        form = ReservationForm()
    
    return render(request, 'core/make_reservation.html', {
        'form': form,
        'attraction': attraction
    })


@login_required
def my_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).order_by('-created_at')
    
    paginator = Paginator(reservations, PAGE_SIZE)
    page = request.GET.get('page')
    
    try:
        reservations_page = paginator.page(page)
    except PageNotAnInteger:
        reservations_page = paginator.page(1)
    except EmptyPage:
        reservations_page = paginator.page(paginator.num_pages)
    
    return render(request, 'core/my_reservations.html', {
        'reservations': reservations_page,
        'page_obj': reservations_page,
        'is_paginated': paginator.num_pages > 1,
    })


@login_required
def cancel_reservation(request, reservation_id):
    reservation = get_object_or_404(Reservation, pk=reservation_id, user=request.user)
    
    if reservation.status == 'pending':
        reservation.status = 'cancelled'
        reservation.save()
        messages.success(request, '预约已取消！')
    else:
        messages.error(request, '只能取消待审核的预约！')
    
    return redirect('my_reservations')


def is_admin(user):
    return user.is_superuser


@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    attractions_count = Attraction.objects.count()
    reservations_count = Reservation.objects.count()
    pending_reservations = Reservation.objects.filter(status='pending').count()
    
    return render(request, 'core/admin/dashboard.html', {
        'attractions_count': attractions_count,
        'reservations_count': reservations_count,
        'pending_reservations': pending_reservations,
    })


@login_required
@user_passes_test(is_admin)
def admin_attractions(request):
    attractions = Attraction.objects.all().order_by('-created_at')
    
    paginator = Paginator(attractions, PAGE_SIZE)
    page = request.GET.get('page')
    
    try:
        attractions_page = paginator.page(page)
    except PageNotAnInteger:
        attractions_page = paginator.page(1)
    except EmptyPage:
        attractions_page = paginator.page(paginator.num_pages)
    
    return render(request, 'core/admin/attractions.html', {
        'attractions': attractions_page,
        'page_obj': attractions_page,
        'is_paginated': paginator.num_pages > 1,
    })


@login_required
@user_passes_test(is_admin)
def admin_attraction_add(request):
    if request.method == 'POST':
        form = AttractionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '景点添加成功！')
            return redirect('admin_attractions')
    else:
        form = AttractionForm()
    
    return render(request, 'core/admin/attraction_form.html', {
        'form': form,
        'title': '添加景点'
    })


@login_required
@user_passes_test(is_admin)
def admin_attraction_edit(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk)
    
    if request.method == 'POST':
        form = AttractionForm(request.POST, request.FILES, instance=attraction)
        if form.is_valid():
            form.save()
            messages.success(request, '景点更新成功！')
            return redirect('admin_attractions')
    else:
        form = AttractionForm(instance=attraction)
    
    return render(request, 'core/admin/attraction_form.html', {
        'form': form,
        'title': '编辑景点'
    })


@login_required
@user_passes_test(is_admin)
def admin_attraction_delete(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk)
    
    reservation_count = Reservation.objects.filter(attraction=attraction).count()
    if reservation_count > 0:
        messages.error(request, f'该景点下还有 {reservation_count} 条预约记录，无法删除！请先处理相关预约。')
        return redirect('admin_attractions')
    
    attraction.delete()
    messages.success(request, '景点删除成功！')
    return redirect('admin_attractions')


@login_required
@user_passes_test(is_admin)
def admin_reservations(request):
    status = request.GET.get('status', '')
    if status:
        reservations = Reservation.objects.filter(status=status).order_by('-created_at')
    else:
        reservations = Reservation.objects.all().order_by('-created_at')
    
    paginator = Paginator(reservations, PAGE_SIZE)
    page = request.GET.get('page')
    
    try:
        reservations_page = paginator.page(page)
    except PageNotAnInteger:
        reservations_page = paginator.page(1)
    except EmptyPage:
        reservations_page = paginator.page(paginator.num_pages)
    
    return render(request, 'core/admin/reservations.html', {
        'reservations': reservations_page,
        'current_status': status,
        'page_obj': reservations_page,
        'is_paginated': paginator.num_pages > 1,
    })


@login_required
@user_passes_test(is_admin)
def admin_reservation_approve(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = 'approved'
    reservation.save()
    messages.success(request, '预约已通过！')
    return redirect('admin_reservations')


@login_required
@user_passes_test(is_admin)
def admin_reservation_reject(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = 'rejected'
    reservation.save()
    messages.success(request, '预约已拒绝！')
    return redirect('admin_reservations')
