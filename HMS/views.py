from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.utils import timezone
from django.contrib import messages
# Create your views here.
def index(request):
    return render(request,'index.html')


def log_view(request):
    return render(request,'index.html')


def admin_home(request):
    student_count = Reg_tbl.objects.count()
    room_count = Room.objects.count()
    announcement_count = Notice.objects.count()
    complaint_count = Complaint.objects.count()
    context = {
        'student_count': student_count,
        'room_count': room_count,
        'announcement_count': announcement_count,
        'complaint_count': complaint_count,
    }
    return render(request,'admin_home.html',context)

def student_home(request):
    return render(request,'student_home.html')


ADMIN_EMAIL='admin@gmail.com'
ADMIN_PASSWORD='admin123'
def log_view(request):
   if request.method == 'POST':
        mail = request.POST.get('email')
        passwords = request.POST.get('password')
        print(mail,passwords)
        if mail == ADMIN_EMAIL and passwords == ADMIN_PASSWORD:
            request.session['role'] = 'admin'
            request.session['mail'] = mail
            return redirect('admin_home')
        obj=Reg_tbl.objects.filter(mail=mail,password=passwords)
        if obj.exists():
            user=obj.first()
            request.session['role']='user'
            request.session['mail']=user.mail
            request.session['user_id']=user.id
            return redirect(student_home)
        else:
            msg='invalid mail and password'
            return render(request,'login.html',{'msg':msg})
   return render(request,'login.html')

def std_view(request):
        if request.method=="POST":
            full_name=request.POST.get('name')
            mobile_no =request.POST.get('mobile')
            mail=request.POST.get('email')
            passwords=request.POST.get('password')
            obj=Reg_tbl.objects.create(
                fullname=full_name,
                mobile_no=mobile_no,
                mail=mail,
                password=passwords
            )
            obj.save()
            send_student_credentials(mail,full_name,passwords)
            return redirect('std_list')
        return render(request,'student.html')


def update_std(request,data_id):
    std=Reg_tbl.objects.get(id=data_id)
    if request.method=='POST':
        full_name=request.POST.get('name')
        mobile_num =request.POST.get('mobile')
        mail=request.POST.get('email')
        passwords=request.POST.get('password')

        std.fullname=full_name
        std.mobile_num=mobile_num
        std.mail=mail
        std.password=passwords
        std.save()
        return redirect('std_list')
    return render(request,'update.html',{'std':std})


def logout_view(request):
    request.session.flush()
    return redirect('log_view')



def std_list(request):
    data=Reg_tbl.objects.all()
    return render(request,'std_list.html',{'data':data})


def delete_std(request,data_id):
    data=Reg_tbl.objects.filter(id=data_id)
    if data.exists():
        data.delete()
    return redirect('std_list')

def room_view(request):
        if request.method=="POST":
            room_number=request.POST.get('room_number')
            room_type=request.POST.get('room_type')
            capacity=request.POST.get('capacity')
            occupied=request.POST.get('occupied')
            floor=request.POST.get('floor')
            description=request.POST.get('description')
            obj=Room.objects.create(
                room_number=room_number,
                room_type=room_type,
                capacity=capacity,
                occupied=occupied,
                floor=floor,
                description=description
            )
            obj.save()
            return redirect('room_list')
        return render(request,'room.html')


def update_room(request,data_id):
    std=Room.objects.get(id=data_id)
    if request.method=='POST':
        room_number=request.POST.get('room_number')
        room_type =request.POST.get('room_type')
        capacity=request.POST.get('capacity')
        occupied=request.POST.get('occupied')
        floor=request.POST.get('floor')
        description=request.POST.get('description')

        std.room_number=room_number
        std.room_type=room_type
        std.capacity=capacity
        std.occupied=occupied
        std.floor=floor
        std.description=description
        std.save()
        return redirect('room_list')
    return render(request,'update_room.html',{'std':std})



def room_list(request):
    data=Room.objects.all()
    return render(request,'room_list.html',{'data':data})



def delete_room(request,data_id):
    data=Room.objects.filter(id=data_id)
    if data.exists():
        data.delete()
    return redirect('room_list')



# View for admin to post a new notice
def post_notice(request):
    if request.method == 'POST':
        title = request.POST['title']
        message = request.POST['message']
        posted_by = request.POST.get('posted_by', 'Admin')
        Notice.objects.create(title=title, message=message, posted_by=posted_by)
        return redirect('notice_list')
    return render(request, 'post_notice.html')

# View for students to see all notices
def notice_list(request):
    notices = Notice.objects.all().order_by('-date_posted')
    return render(request, 'notice_list.html', {'notices': notices})






def submit_complaint(request):
    # Check if GET parameters exist
    if request.method == "GET" and 'student_name' in request.GET:
        student_name = request.GET.get('student_name')
        message = request.GET.get('message')

        # Save the complaint
        Complaint.objects.create(
            student_name=student_name,
            message=message,
            date_submitted=timezone.now()
        )
        return render(request, 'complaint_success.html', {'student_name': student_name})
    
    return render(request, 'submit_complaint.html')

def view_complaints(request):
    complaints = Complaint.objects.all().order_by('-date_submitted')
    return render(request, 'view_complaints.html', {'complaints': complaints})

# View all complaints
def view_complaints(request):
    complaints = Complaint.objects.all().order_by('-date_submitted')
    return render(request, 'view_complaints.html', {'complaints': complaints})

# Hostel reply to a complaint
def reply_complaint(request, complaint_id):
    complaint = get_object_or_404(Complaint, id=complaint_id)
    if request.method == "POST":
        complaint.reply = request.POST.get('reply')
        complaint.replied_on = timezone.now()
        complaint.save()
    return redirect('view_complaints')


def view_std_com(request):
    complaints = Complaint.objects.all().order_by('-date_submitted')
    return render(request, 'view_std_com.html', {'complaints': complaints})


def book_now(request):
    data=Room.objects.all()
    return render(request,'book_now.html',{'data':data})




def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)

    if room.is_booked:
        messages.warning(request, "⚠️ Sorry, this room is already booked.")
    else:
        room.is_booked = True
        room.save()
        messages.success(request, f"✅ Room {room.room_number} booked successfully!")

    return redirect('available_rooms')  # change to your actual template name



def available_rooms(request):
    
    return render(request,'available_rooms.html')





# app_name/utils.py
from django.conf import settings
from django.core.mail import send_mail

def send_student_credentials(student_email, student_name, password):
    subject = " Hostel Portal - Student Account Created"
    message = f"""
    Hello {student_name},

    Welcome to the Hostel Management System!

    Your student account has been successfully created.

     Email: {student_email}
     Password: {password}

    Please log in to your account and change your password after your first login.

    Regards,  
    Hostel Administration
    """
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [student_email]

    send_mail(subject, message, from_email, recipient_list, fail_silently=False)



def student_profile(request):
    if 'user_id' not in request.session:
        return redirect('student_home')  # Redirect if not logged in

    student = Reg_tbl.objects.get(id=request.session['user_id'])
    return render(request, 'student_profile.html', {'student': student})