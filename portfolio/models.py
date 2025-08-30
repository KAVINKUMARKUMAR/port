from django.db import models

class Tech(models.Model):
    name = models.CharField(max_length=50)
    logo = models.ImageField("Tech Logo", upload_to='tech_logos/')

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField("Project Image", upload_to='project_images/')
    highlights = models.JSONField(default=list, blank=True)
    tech = models.ManyToManyField(Tech, related_name='projects')

    def __str__(self):
        return self.title

class Experience(models.Model):
    date_range = models.CharField(max_length=100)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    remote = models.CharField(max_length=100, blank=True)
    job_title = models.CharField(max_length=255)
    descriptions = models.JSONField()
    skills = models.ManyToManyField(Tech, related_name='experiences')

    def __str__(self):
        return f"{self.job_title} at {self.company}"
    

class Message(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    date = models.DateField(null=True, blank=True)   # store date only
    time = models.TimeField(null=True, blank=True)   # store time only
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email}) on {self.date} at {self.time}"