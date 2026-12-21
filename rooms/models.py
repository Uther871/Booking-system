from django.db import models

#3 

# model "Review": user, room, rating, comment, created_at, updated_at
class Review(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name='reviews')
    room = models.ForeignKey('Room', on_delete=models.CASCADE, related_name='reviews')
    rating = models.FloatField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
# model "Room": number, capacity, price, description, floors, rating, rewiews  category, image, created_at, updated_at
class Room(models.Model):
    CATEGORY_CHOICES = [
        ('econom', 'Econom'),
        ('Standard', 'Standard'),
        ('luxury', 'Luxury'),
    ]
    
    number = models.IntegerField(max_length=10)
    capacity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    floors = models.IntegerField()
    rating = models.FloatField(default=0.0)
    reviews = models.ManyToManyField('Review', related_name='rooms', blank=True)
    image = models.ImageField(upload_to='room_images/', blank=True, null=True)
    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='rooms')
#model "User": username, email, password, first_name, last_name, created_at, updated_at

#model 

