from django.db import models
from django.utils.text import slugify
# Create your models here.
class UserCredentials(models.Model):
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=255)
    macpassword=models.CharField(max_length=255,null=True,blank=True)
    first_name=models.CharField(max_length=255,null=True,blank=True)
    last_name=models.CharField(max_length=255,null=True,blank=True)
    country=models.CharField(max_length=255,null=True,blank=True)
    birthday=models.DateField(max_length=255,null=True,blank=True)
    phone_number=models.CharField(max_length=255,null=True,blank=True)

    def __str__(self):
        return self.username
class GeneratedLink(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    data = models.JSONField()

    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

            original_slug = self.slug
            counter = 2

            while GeneratedLink.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title