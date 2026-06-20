from django.shortcuts import render, redirect
from .models import Event, Booking, User


def login(request):
    return render(request, 'login.html')


# ---------------- USER LOGIN ----------------

def user_login(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
            if user.password == password:
                request.session['user_email'] = user.email
                request.session['user_name'] = user.name
            
            
                return redirect('user_dashboard')

            return render(
                request,
                'user-login.html',
                {'error': 'Wrong Email or Password'}
            )

        except User.DoesNotExist:

            return render(
                request,
                'user-login.html',
                {'error': 'Wrong Email or Password'}
            )

    return render(request, 'user-login.html')


# ---------------- USER DASHBOARD ----------------

def user_dashboard(request):
    
    if not request.session.get('user_email'):
        return redirect('user_login')

    return render(
        request,
        'user-dashboard.html',
        {
            'user_name': request.session.get('user_name')
        }
    )
    


# ---------------- EVENTS ----------------

def events(request):

    events = Event.objects.all()

    return render(
        request,
        'events.html',
        {
            'events': events
        }
    )


# ---------------- BOOK EVENT ----------------

def book_event(request):
    
    # Check if user is logged in
    if not request.session.get('user_email'):
        return redirect('user_login')

    events = Event.objects.all()

    if request.method == "POST":

        selected_event = Event.objects.get(
            id=request.POST['event']
        )

        requested_seats = int(
            request.POST['seats']
        )

        available = selected_event.available_seats()

        if requested_seats > available:

            return render(
                request,
                'book-event.html',
                {
                    'events': events,
                    'error': 'Not enough seats available.'
                }
            )

        Booking.objects.create(
            user_name=request.session.get('user_name'),
            email=request.session.get('user_email'),
            phone=request.POST['phone'],
            event=selected_event,
            seats=request.POST['seats'],
            notes=request.POST['notes']
        )

        return redirect('my_bookings')

    return render(
        request,
        'book-event.html',
        {
            'events': events
        }
    )

# ---------------- MY BOOKINGS ----------------

def my_bookings(request):
    
    email = request.session.get('user_email')

    if not email:
        return redirect('user_login')

    bookings = Booking.objects.filter(
        email=email
    )

    return render(
        request,
        'my-bookings.html',
        {
            'bookings': bookings
        }
    )

# ---------------- CANCEL BOOKING ----------------

def cancel_booking(request, id):
    
    email = request.session.get('user_email')

    if not email:
        return redirect('user_login')

    booking = Booking.objects.get(
        id=id,
        email=email
    )

    booking.delete()

    return redirect('my_bookings')


# ---------------- ADMIN LOGIN ----------------

def admin_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == "admin" and password == "admin123":

            return redirect('admin_dashboard')

        return render(
            request,
            'admin-login.html',
            {
                'error': 'Wrong User ID or Password'
            }
        )

    return render(
        request,
        'admin-login.html'
    )


# ---------------- ADMIN DASHBOARD ----------------

def admin_dashboard(request):
    return render(
        request,
        'admin-dashboard.html'
    )


# ---------------- CREATE EVENT ----------------

def create_event(request):

    if request.method == "POST":

        Event.objects.create(

            event_name=request.POST['event_name'],

            event_date=request.POST['event_date'],

            venue=request.POST['venue'],

            seats=request.POST['seats'],

            description=request.POST['description']

        )

        return redirect(
            'admin_dashboard'
        )

    return render(
        request,
        'create-event.html'
    )


# ---------------- ADD EVENT ----------------

def add_event(request):
    return render(
        request,
        'add-event.html'
    )


# ---------------- REGISTERED USERS ----------------

def registered_details(request):

    bookings = Booking.objects.all()

    return render(
        request,
        'registered-details.html',
        {
            'bookings': bookings
        }
    )


# ---------------- DELETE EVENT ----------------

def delete_event(request, id):

    event = Event.objects.get(id=id)

    event.delete()

    return redirect(
        'delete_event_list'
    )


def delete_event_list(request):

    events = Event.objects.all()

    return render(
        request,
        'delete-event.html',
        {
            'events': events
        }
    )


# ---------------- REGISTER USER ----------------

def register(request):

    if request.method == "POST":

        User.objects.create(

            name=request.POST['name'],

            email=request.POST['email'],

            password=request.POST['password']

        )

        return redirect(
            'user_login'
        )

    return render(
        request,
        'register.html'
    )


# ---------------- DELETE BOOKING PAGE ----------------

def delete_booking(request):
    return render(
        request,
        'delete-booking.html'
    )
    
    
def logout_user(request):
    
    request.session.flush()

    return redirect('login')