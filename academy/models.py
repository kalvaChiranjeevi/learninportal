from django.db import models

# Create your models here.
class Trainer(models.Model):
    Frist_name = models.CharField(max_length=30)
    Last_name = models.CharField(max_length=30)
    experience = models.IntegerField()
    email = models.EmailField()
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.Frist_name
    
class Course(models.Model):
    course_name = models.CharField(max_length=30)
    duration = models.CharField(max_length=50)
    trainer = models.ForeignKey(Trainer, on_delete = models.SET_NULL, null=True , blank=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    description = models.TextField()

    def __str__(self):
        return self.course_name
    
class Students(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True , blank=True)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, null=True , blank=True)
    isActive = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name