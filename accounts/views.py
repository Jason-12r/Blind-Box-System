def login_page(request):
    return render(request, 'accounts/login.html')

def register_page(request):
    return render(request, 'accounts/register.html')

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not username or not password:
            messages.error(request, '用户名和密码不能为空')
        else:
            if User.objects.filter(username=username).exists():
                messages.error(request, '用户名已存在')
            else:
                user = User.objects.create_user(username=username, password=password)
                user.save()
                messages.success(request, '注册成功，请登录')
                return redirect('login')

    return render(request, 'accounts/register.html')

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.core.cache import cache
from django.core.mail import send_mail
import random

def generate_verification_code(length=6):
    return ''.join([str(random.randint(0, 9)) for _ in range(length)])

def send_verification_code(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if not email:
            return render(request, 'accounts/send_code.html', {'error': '邮箱不能为空'})

        code = generate_verification_code()
        cache.set(f'verification_code_{email}', code, 300)  # 300 秒 = 5 分钟

        send_mail(
            subject='【注册验证】您的验证码',
            message=f'您的验证码是：{code}，5分钟内有效。',
            from_email='your_qq@qq.com',  # 替换为你的 QQ 邮箱
            recipient_list=[email],
            fail_silently=False,
        )

        return render(request, 'accounts/send_code.html', {'success': '验证码已发送！请查收邮件'})

    return render(request, 'accounts/send_code.html')