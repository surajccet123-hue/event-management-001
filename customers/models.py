from django.db import models


class Event(models.Model):
    event_name = models.CharField(max_length=100)
    event_date = models.DateField()
    venue = models.CharField(max_length=100)
    seats = models.IntegerField()
    description = models.TextField()

    # Total occupied seats
    def occupied_seats(self):
        return sum(
            booking.seats
            for booking in self.booking_set.all()
        )

    # Remaining available seats
    def available_seats(self):
        return self.seats - self.occupied_seats()

    def __str__(self):
        return self.event_name


class Booking(models.Model):
    user_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE
    )

    # Number of seats booked
    seats = models.IntegerField(default=1)

    # Optional notes
    notes = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user_name


class User(models.Model):
    name = models.CharField(max_length=100)

    email = models.EmailField(
        unique=True
    )

    password = models.CharField(
        max_length=100
    )

    def __str__(self):
        return self.name